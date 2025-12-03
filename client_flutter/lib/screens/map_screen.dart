import 'dart:async';
import 'package:flutter/material.dart';
import 'package:geolocator/geolocator.dart';
import '../utils/server_api.dart';
import 'package:flutter_map/flutter_map.dart';
import 'package:latlong2/latlong.dart' as latlng;
import 'package:permission_handler/permission_handler.dart';

class MapScreen extends StatefulWidget {
  final String phoneNumber;
  MapScreen({required this.phoneNumber});

  @override
  _MapScreenState createState() => _MapScreenState();
}

class _MapScreenState extends State<MapScreen> {
  final MapController _mapController = MapController();
  final latlng.LatLng _initialPos = latlng.LatLng(34.728, 10.715);
  List<Marker> _markers = [];
  Timer? _timer; // Make nullable to prevent crash
  latlng.LatLng? _currentPos;
  bool _isTracking = false;
  // Keep a list of all devices with their last known position
  // This will be used to show a sidebar list and jump to a device on tap
  List<_DeviceLocation> _devices = [];

  @override
  void initState() {
    super.initState();
    // Wait for widget to be fully built before requesting permission
    WidgetsBinding.instance.addPostFrameCallback((_) {
      if (mounted) {
        _requestLocationPermission();
      }
    });
  }

  Future<void> _requestLocationPermission() async {
    // Check if location services are enabled
    bool serviceEnabled = await Geolocator.isLocationServiceEnabled();
    if (!serviceEnabled) {
      _showPermissionDialog(
        'Location Services Disabled',
        'Please enable location services in your device settings.',
      );
      return;
    }

    // Check location permission
    LocationPermission permission = await Geolocator.checkPermission();

    if (permission == LocationPermission.denied) {
      // Request permission
      permission = await Geolocator.requestPermission();
      if (permission == LocationPermission.denied) {
        _showPermissionDialog(
          'Location Permission Denied',
          'Location permission is required to track your position. Please grant permission in app settings.',
        );
        return;
      }
    }

    if (permission == LocationPermission.deniedForever) {
      _showPermissionDialog(
        'Location Permission Permanently Denied',
        'Location permission is permanently denied. Please enable it in app settings.',
      );
      return;
    }

    // Permission granted, start tracking
    if (permission == LocationPermission.whileInUse ||
        permission == LocationPermission.always) {
      _startTracking();
    }
  }

  void _showPermissionDialog(String title, String message) {
    if (!mounted) return; // Check if widget is still mounted

    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (BuildContext context) {
        return AlertDialog(
          title: Text(title),
          content: Text(message),
          actions: [
            TextButton(
              onPressed: () async {
                Navigator.of(context).pop();
                // Open app settings
                await openAppSettings();
                // Try requesting permission again after a delay
                Future.delayed(Duration(seconds: 2), () {
                  if (mounted) {
                    _requestLocationPermission();
                  }
                });
              },
              child: Text('Open Settings'),
            ),
            TextButton(
              onPressed: () {
                Navigator.of(context).pop();
              },
              child: Text('Cancel'),
            ),
          ],
        );
      },
    );
  }

  void _startTracking() {
    if (_isTracking) return; // Prevent multiple timers

    _isTracking = true;

    // Get initial location immediately with better accuracy
    _getLocationAndUpdate();

    // Update location every 10 seconds as specified
    _timer = Timer.periodic(Duration(seconds: 10), (_) async {
      await _getLocationAndUpdate();
    });
  }

  Future<void> _getLocationAndUpdate() async {
    if (!mounted) return; // Check if widget is still mounted

    try {
      // Check permission before getting location
      LocationPermission permission = await Geolocator.checkPermission();
      if (permission == LocationPermission.denied ||
          permission == LocationPermission.deniedForever) {
        print("Location permission not granted");
        _isTracking = false;
        _timer?.cancel();
        _timer = null;
        return;
      }

      Position pos = await Geolocator.getCurrentPosition(
          desiredAccuracy: LocationAccuracy.high,
          timeLimit: Duration(seconds: 10));

      // Debug: Print actual location
      print(
          "📍 Location retrieved: Lat=${pos.latitude}, Lng=${pos.longitude}, Accuracy=${pos.accuracy}m");

      if (!mounted) return; // Check again after async operation

      setState(() {
        _currentPos = latlng.LatLng(pos.latitude, pos.longitude);
        // Center map on actual location
        _mapController.move(_currentPos!, 15.0);
      });

      // Send coordinates to randomly selected server and get all devices
      final allDevices = await ServerAPI.sendLocation(
          widget.phoneNumber, pos.latitude, pos.longitude);

      if (!mounted) return; // Check again after async operation

      _updateMarkers(allDevices);
    } catch (e) {
      print("Error getting location: $e");
      // If permission denied, try requesting again
      if (e.toString().contains('permission') ||
          e.toString().contains('denied')) {
        if (mounted) {
          _isTracking = false;
          _timer?.cancel();
          _timer = null;
          _requestLocationPermission();
        }
      }
    }
  }

  void _updateMarkers(List<dynamic> devices) {
    if (!mounted) return; // Check if widget is still mounted

    List<Marker> newMarkers = [];
    List<_DeviceLocation> newDevices = [];
    devices.forEach((d) {
      final id = d['id'];
      // Backend returns: {"id": "...", "latitude": ..., "longitude": ..., "timestamp": "..."}
      final rawLat = d['latitude'] ?? d['content']?['latitude'];
      final rawLng = d['longitude'] ?? d['content']?['longitude'];

      final double? lat =
          rawLat is num ? rawLat.toDouble() : double.tryParse('$rawLat');
      final double? lng =
          rawLng is num ? rawLng.toDouble() : double.tryParse('$rawLng');

      if (lat != null && lng != null) {
        final devicePos = latlng.LatLng(lat, lng);

        newMarkers.add(
          Marker(
            point: devicePos,
            width: 80,
            height: 80,
            child: Column(
              mainAxisSize: MainAxisSize.min,
              children: [
                Container(
                  padding: EdgeInsets.all(4),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(4),
                    boxShadow: [
                      BoxShadow(
                        color: Colors.black26,
                        blurRadius: 4,
                        offset: Offset(0, 2),
                      ),
                    ],
                  ),
                  child: Text(
                    "Device $id",
                    style: TextStyle(
                      fontSize: 10,
                      fontWeight: FontWeight.bold,
                      color: Colors.black87,
                    ),
                  ),
                ),
                Icon(
                  Icons.location_on,
                  color: Colors.red,
                  size: 40,
                ),
              ],
            ),
          ),
        );

        // Save device for sidebar list
        newDevices.add(
          _DeviceLocation(
            id: id?.toString() ?? 'Unknown',
            position: devicePos,
          ),
        );
      }
    });

    if (mounted) {
      setState(() {
        _markers = newMarkers;
        _devices = newDevices;
      });
    }
  }

  @override
  void dispose() {
    _timer?.cancel(); // Safe cancel - only if timer exists
    _isTracking = false;
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: _buildDeviceDrawer(),
      appBar: AppBar(
        title: Text('Location Tracker - Fog Computing'),
        backgroundColor: Colors.teal,
      ),
      body: Stack(
        children: [
          FlutterMap(
            mapController: _mapController,
            options: MapOptions(
              initialCenter: _currentPos ?? _initialPos,
              initialZoom: 15.0, // Higher zoom to see location better
              onMapReady: () {
                // When map is ready, center on current location if available
                if (_currentPos != null) {
                  _mapController.move(_currentPos!, 15.0);
                }
              },
            ),
            children: [
              TileLayer(
                urlTemplate: 'https://tile.openstreetmap.org/{z}/{x}/{y}.png',
                userAgentPackageName: 'com.example.client_flutter',
              ),
              MarkerLayer(
                markers: _markers,
              ),
              // Show current location if available
              if (_currentPos != null)
                MarkerLayer(
                  markers: [
                    Marker(
                      point: _currentPos!,
                      width: 60,
                      height: 60,
                      child: Icon(
                        Icons.my_location,
                        color: Colors.blue,
                        size: 40,
                      ),
                    ),
                  ],
                ),
            ],
          ),
          // Show location info overlay
          if (_currentPos != null)
            Positioned(
              top: 10,
              left: 10,
              right: 10,
              child: Card(
                color: Colors.white.withOpacity(0.9),
                child: Padding(
                  padding: EdgeInsets.all(8),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Your Location:',
                        style: TextStyle(
                          fontWeight: FontWeight.bold,
                          fontSize: 12,
                        ),
                      ),
                      Text(
                        'Lat: ${_currentPos!.latitude.toStringAsFixed(6)}',
                        style: TextStyle(fontSize: 11),
                      ),
                      Text(
                        'Lng: ${_currentPos!.longitude.toStringAsFixed(6)}',
                        style: TextStyle(fontSize: 11),
                      ),
                      Text(
                        'Devices: ${_markers.length}',
                        style: TextStyle(fontSize: 11, color: Colors.teal),
                      ),
                    ],
                  ),
                ),
              ),
            ),
        ],
      ),
      floatingActionButton: FloatingActionButton(
        child: Icon(Icons.my_location),
        onPressed: () {
          if (_currentPos != null) {
            _mapController.move(_currentPos!, 15.0);
          }
        },
      ),
    );
  }
}

/// Simple model to store device id and last known map position
class _DeviceLocation {
  final String id;
  final latlng.LatLng position;

  _DeviceLocation({required this.id, required this.position});
}

extension on _MapScreenState {
  /// Build a sidebar drawer listing all devices.
  /// When the user taps a device, the map recenters on that device.
  Widget _buildDeviceDrawer() {
    return Drawer(
      child: SafeArea(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Padding(
              padding: const EdgeInsets.all(16.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Column(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Text(
                            'Devices',
                            style: TextStyle(
                              fontSize: 20,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                          SizedBox(height: 4),
                          Text(
                            'Tap a device to jump to its position',
                            style: TextStyle(
                                fontSize: 12, color: Colors.grey[700]),
                          ),
                        ],
                      ),
                      IconButton(
                        tooltip: 'Sync devices now',
                        icon: Icon(Icons.refresh, color: Colors.teal),
                        onPressed: () async {
                          // Force an immediate refresh from server
                          await _getLocationAndUpdate();
                        },
                      ),
                    ],
                  ),
                ],
              ),
            ),
            Divider(height: 1),
            Expanded(
              child: _devices.isEmpty
                  ? Center(
                      child: Padding(
                        padding: const EdgeInsets.all(16.0),
                        child: Text(
                          'No devices yet.\nWait a few seconds while locations are received.',
                          textAlign: TextAlign.center,
                          style: TextStyle(fontSize: 13, color: Colors.grey[700]),
                        ),
                      ),
                    )
                  : ListView.builder(
                      itemCount: _devices.length,
                      itemBuilder: (context, index) {
                        final device = _devices[index];
                        return ListTile(
                          leading: Icon(Icons.person_pin_circle,
                              color: Colors.teal),
                          title: Text('Device ${device.id}'),
                          subtitle: Text(
                            'Lat: ${device.position.latitude.toStringAsFixed(5)}, '
                            'Lng: ${device.position.longitude.toStringAsFixed(5)}',
                            style: TextStyle(fontSize: 12),
                          ),
                          onTap: () {
                            Navigator.of(context).pop(); // close drawer
                            _mapController.move(device.position, 15.0);
                          },
                        );
                      },
                    ),
            ),
          ],
        ),
      ),
    );
  }
}
