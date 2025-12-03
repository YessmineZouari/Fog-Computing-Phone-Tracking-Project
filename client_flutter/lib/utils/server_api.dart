import 'dart:convert';
import 'package:http/http.dart' as http;
import 'dart:math';

class ServerAPI {
  // All 4 fog servers - clients will randomly select one
  // IMPORTANT:
  // - For Android Emulator: use 10.0.2.2 (special IP that maps to host PC)
  // - For Physical Device: use your PC's IP address (e.g., 192.168.1.100)
  // - For iOS Simulator: use localhost
  // - For Web: use localhost

  // IMPORTANT: For physical devices, use your PC's IP address
  // Your PC IP: 192.168.0.7 (WiFi network)
  // If this doesn't work, check other IPs: 192.168.56.1, 192.168.47.1, 172.22.208.1
  static const String SERVER_HOST =
      "192.168.0.7"; // Physical device - YOUR PC IP
  // static const String SERVER_HOST = "10.0.2.2"; // Android emulator (uncomment for emulator)

  static List<String> servers = [
    "https://fogdemo.loca.lt/position", // use the URL from your lt --port 5000
  ];

  /// Send location to a randomly selected fog server
  /// Returns list of all client locations from the fog network
  static Future<List<dynamic>> sendLocation(
      String id, double lat, double lng) async {
    // Randomly select one of the 4 servers
    String selectedServer = servers[Random().nextInt(servers.length)];

    final payload = {
      'id': id,
      'content': {'latitude': lat, 'longitude': lng}
    };

    print("📤 Sending location to: $selectedServer");
    print("📤 Payload: $payload");

    try {
      final resp = await http
          .post(Uri.parse(selectedServer),
              headers: {'Content-Type': 'application/json'},
              body: json.encode(payload))
          .timeout(Duration(seconds: 10));

      print("📥 Response status: ${resp.statusCode}");
      print("📥 Response body: ${resp.body}");

      if (resp.statusCode == 200) {
        final locations = json.decode(resp.body) as List<dynamic>;
        print("✅ Received ${locations.length} locations from server");
        return locations;
      } else {
        print("❌ Server error: ${resp.statusCode} - ${resp.body}");
      }
    } catch (e) {
      print("❌ Error connecting to server $selectedServer: $e");
      print("💡 Tip: Make sure:");
      print("   1. All 4 fog servers are running");
      print(
          "   2. Server IP is correct (10.0.2.2 for emulator, PC IP for device)");
      print("   3. Firewall allows connections");
      // Try to get positions from any available server
      return await _getPositionsFromAnyServer();
    }
    return [];
  }

  /// Get all positions from any available server (fallback)
  static Future<List<dynamic>> _getPositionsFromAnyServer() async {
    print("🔄 Trying to get positions from any available server...");
    for (String server in servers) {
      try {
        String positionsUrl = server.replaceAll('/position', '/positions');
        print("   Trying: $positionsUrl");
        final resp = await http
            .get(Uri.parse(positionsUrl))
            .timeout(Duration(seconds: 5));

        if (resp.statusCode == 200) {
          final locations = json.decode(resp.body) as List<dynamic>;
          print("✅ Got ${locations.length} locations from $positionsUrl");
          return locations;
        }
      } catch (e) {
        print("   ❌ Failed: $e");
        continue; // Try next server
      }
    }
    print("❌ Could not connect to any server");
    return [];
  }
}
