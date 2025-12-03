# Fog Computing Phone Tracking System

A distributed fog computing system for real-time phone location tracking using Flask servers and TCP communication.

## Architecture

- **4 Flask Servers**: All servers act as both entry points and fog nodes
  - Server 1: HTTP Port 5000, TCP Port 6000
  - Fog Node 2: HTTP Port 5001, TCP Port 6001
  - Fog Node 3: HTTP Port 5002, TCP Port 6002
  - Fog Node 4: HTTP Port 5003, TCP Port 6003

- **Clients**: Flutter apps randomly select any of the 4 servers to send GPS data
- **Communication**: 
  - Client → Server: HTTP POST (random server selection)
  - Server → Fog Nodes: TCP broadcast
  - Fog Nodes ↔ Fog Nodes: TCP synchronization
  - Client ← Server: HTTP GET (returns all locations)

## Setup Instructions

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Flutter SDK (for client app)
- 4 smartphones or emulators (for testing)

### Backend Setup (Python Servers)

1. **Navigate to fog_server directory:**
   ```bash
   cd fog_server
   ```

2. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **For Single PC Deployment (Development/Testing):**
   
   Open 4 terminal windows and run each server:
   
   **Terminal 1 - Server 1:**
   ```bash
   python run_server1.py
   ```
   
   **Terminal 2 - Fog Node 2:**
   ```bash
   python run_fog2.py
   ```
   
   **Terminal 3 - Fog Node 3:**
   ```bash
   python run_fog3.py
   ```
   
   **Terminal 4 - Fog Node 4:**
   ```bash
   python run_fog4.py
   ```

4. **For Distributed Deployment (4 PCs):**
   
   On each PC, edit `config.py` or use environment variables:
   
   **PC 1 (Server 1):**
   - Edit `config.py` and set fog node hosts to actual IPs:
     ```python
     "fog_nodes": [
         {"id": "fog2", "host": "192.168.1.101", ...},
         {"id": "fog3", "host": "192.168.1.102", ...},
         {"id": "fog4", "host": "192.168.1.103", ...}
     ]
     ```
   - Run: `python run_server1.py`
   
   **PC 2 (Fog Node 2):**
   - Edit `config.py` with correct IPs
   - Run: `python run_fog2.py`
   
   **PC 3 (Fog Node 3):**
   - Edit `config.py` with correct IPs
   - Run: `python run_fog3.py`
   
   **PC 4 (Fog Node 4):**
   - Edit `config.py` with correct IPs
   - Run: `python run_fog4.py`

### Flutter Client Setup

1. **Navigate to client_flutter directory:**
   ```bash
   cd client_flutter
   ```

2. **Install Flutter dependencies:**
   ```bash
   flutter pub get
   ```

3. **Update server IPs (if using distributed deployment):**
   
   Edit `lib/utils/server_api.dart`:
   ```dart
   static List<String> servers = [
     "http://192.168.1.100:5000/position",  // Server 1 IP
     "http://192.168.1.101:5001/position",  // Fog Node 2 IP
     "http://192.168.1.102:5002/position",  // Fog Node 3 IP
     "http://192.168.1.103:5003/position",  // Fog Node 4 IP
   ];
   ```

4. **Build and run on device:**
   ```bash
   flutter run
   ```

   Or build APK:
   ```bash
   flutter build apk
   ```

## Testing Instructions

### 1. Test Backend Servers

**Test individual server health:**
```bash
curl http://localhost:5000/health
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health
```

**Test sending location (simulate client):**
```bash
curl -X POST http://localhost:5000/position \
  -H "Content-Type: application/json" \
  -d '{"id": "test_client_1", "content": {"latitude": 34.728, "longitude": 10.715}}'
```

**Test getting all positions:**
```bash
curl http://localhost:5000/positions
```

### 2. Test Fog Node Synchronization

1. Start all 4 servers
2. Send location to Server 1:
   ```bash
   curl -X POST http://localhost:5000/position \
     -H "Content-Type: application/json" \
     -d '{"id": "client1", "content": {"latitude": 34.728, "longitude": 10.715}}'
   ```

3. Check if Fog Node 2 received it:
   ```bash
   curl http://localhost:5001/positions
   ```

4. Send location to Fog Node 3:
   ```bash
   curl -X POST http://localhost:5001/position \
     -H "Content-Type: application/json" \
     -d '{"id": "client2", "content": {"latitude": 34.730, "longitude": 10.720}}'
   ```

5. Verify all servers have both locations:
   ```bash
   curl http://localhost:5000/positions
   curl http://localhost:5002/positions
   curl http://localhost:5003/positions
   ```

### 3. Test Flutter App

1. **Start all 4 backend servers**

2. **Run Flutter app on 4 devices/emulators:**
   - Each device should use a different phone number/ID
   - Grant location permissions when prompted

3. **Verify behavior:**
   - Each app sends location every 10 seconds
   - Each app randomly selects a server
   - All apps should see all 4 device locations on the map
   - Locations update every 10 seconds

### 4. Monitor Logs

Watch server logs to see:
- Which server receives client requests
- TCP synchronization between fog nodes
- Location updates being broadcast

Example log output:
```
[server1] Received location from client client1: (34.728, 10.715)
[server1] Sent update to fog2 at localhost:6001
[fog2] Received location update from server1: client1
```

## Troubleshooting

### Port Already in Use
If you get "Address already in use" error:
- Check if another process is using the port: `netstat -ano | findstr :5000` (Windows)
- Kill the process or change port in `config.py`

### TCP Connection Refused
- Ensure all fog nodes are running
- Check firewall settings (allow TCP ports 6000-6003)
- Verify IP addresses in `config.py` for distributed deployment

### Flutter App Can't Connect
- Verify backend servers are running
- Check server IPs in `server_api.dart`
- Ensure phone and PC are on same network
- For Android emulator, use `10.0.2.2` instead of `localhost`

### Locations Not Syncing
- Check TCP server logs for connection errors
- Verify all fog nodes are in each other's configuration
- Ensure TCP ports (6000-6003) are not blocked by firewall

## Project Structure

```
fog_server/
├── fog_node.py          # Main fog node server class
├── tcp_handler.py       # TCP communication handler
├── location_manager.py   # Location data storage
├── config.py            # Configuration for all nodes
├── run_server1.py       # Launcher for Server 1
├── run_fog2.py          # Launcher for Fog Node 2
├── run_fog3.py          # Launcher for Fog Node 3
├── run_fog4.py          # Launcher for Fog Node 4
├── requirements.txt     # Python dependencies
└── README.md           # This file

client_flutter/
├── lib/
│   ├── main.dart
│   ├── screens/
│   │   ├── login_screen.dart
│   │   └── map_screen.dart
│   └── utils/
│       └── server_api.dart
└── pubspec.yaml
```

## API Endpoints

### POST /position
Send client location to server.

**Request:**
```json
{
  "id": "client_id",
  "content": {
    "latitude": 34.728,
    "longitude": 10.715
  }
}
```

**Response:**
```json
[
  {
    "id": "client1",
    "latitude": 34.728,
    "longitude": 10.715,
    "timestamp": "2024-01-01T12:00:00"
  },
  {
    "id": "client2",
    "latitude": 34.730,
    "longitude": 10.720,
    "timestamp": "2024-01-01T12:00:10"
  }
]
```

### GET /positions
Get all client locations.

**Response:** Same as POST /position response

### GET /health
Health check endpoint.

**Response:**
```json
{
  "status": "healthy",
  "node_id": "server1",
  "location_count": 2
}
```

## Notes

- Location updates occur every 10 seconds
- All servers maintain synchronized location database via TCP
- Clients randomly select which server to use
- System is designed for 4 clients and 4 fog nodes
- For production, consider adding authentication, encryption, and persistent storage

