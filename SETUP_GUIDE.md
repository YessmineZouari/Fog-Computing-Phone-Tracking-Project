# Complete Setup Guide - Fog Computing Phone Tracking

## 🚀 Quick Start (5 Minutes)

### Step 1: Backend Setup (Python)

1. **Open terminal/command prompt and navigate to project:**
   ```bash
   cd fog_server
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start all 4 servers:**

   **Windows:**
   - Double-click `start_all_servers.bat` OR
   - Open 4 separate terminals and run:
     ```bash
     python run_server1.py
     python run_fog2.py
     python run_fog3.py
     python run_fog4.py
     ```

   **Linux/Mac:**
   ```bash
   chmod +x start_all_servers.sh
   ./start_all_servers.sh
   ```

   You should see 4 windows/processes running, each showing:
   ```
   [server1] Starting HTTP server on port 5000
   [server1] TCP server started on port 6000
   ```

### Step 2: Flutter Client Setup

1. **Navigate to Flutter app:**
   ```bash
   cd client_flutter
   ```

2. **Install dependencies:**
   ```bash
   flutter pub get
   ```

3. **Update server IP (if needed):**
   
   For **single PC testing** (default):
   - No changes needed, uses `localhost`
   
   For **distributed deployment** (4 different PCs):
   - Edit `lib/utils/server_api.dart`
   - Replace `localhost` with actual IP addresses:
     ```dart
     static List<String> servers = [
       "http://192.168.1.100:5000/position",  // PC 1 IP
       "http://192.168.1.101:5001/position",  // PC 2 IP
       "http://192.168.1.102:5002/position",  // PC 3 IP
       "http://192.168.1.103:5003/position",  // PC 4 IP
     ];
     ```

4. **Run on device:**
   ```bash
   flutter run
   ```

   Or build APK:
   ```bash
   flutter build apk
   ```

## ✅ Verification Steps

### 1. Test Backend is Running

Open browser or use curl:
```bash
curl http://localhost:5000/health
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health
```

Expected response:
```json
{"status": "healthy", "node_id": "server1", "location_count": 0}
```

### 2. Test Location Sending

```bash
curl -X POST http://localhost:5000/position \
  -H "Content-Type: application/json" \
  -d '{"id": "test1", "content": {"latitude": 34.728, "longitude": 10.715}}'
```

Expected: Returns JSON array with location data

### 3. Test Fog Synchronization

1. Send location to Server 1:
   ```bash
   curl -X POST http://localhost:5000/position \
     -H "Content-Type: application/json" \
     -d '{"id": "client1", "content": {"latitude": 34.728, "longitude": 10.715}}'
   ```

2. Check if Fog Node 2 received it:
   ```bash
   curl http://localhost:5001/positions
   ```

3. Should see `client1` in the response from Fog Node 2

### 4. Test Flutter App

1. Ensure all 4 backend servers are running
2. Install app on 4 devices (or use emulators)
3. Enter different phone numbers for each device
4. Grant location permissions
5. Verify:
   - Map shows your current location
   - After 10 seconds, other devices appear (if running)
   - Locations update every 10 seconds

## 🔧 Troubleshooting

### Problem: "Port already in use"

**Solution:**
- Find process using port: `netstat -ano | findstr :5000` (Windows)
- Kill process or change port in `config.py`

### Problem: "Module not found" or import errors

**Solution:**
- Ensure you're in `fog_server` directory when running scripts
- Reinstall: `pip install -r requirements.txt`

### Problem: Flutter app can't connect

**Solutions:**
- Verify all 4 servers are running
- Check server IPs in `server_api.dart`
- For Android emulator: Use `10.0.2.2` instead of `localhost`
- Ensure phone and PC on same WiFi network
- Check firewall allows ports 5000-5003

### Problem: Locations not syncing between fog nodes

**Solutions:**
- Check TCP ports (6000-6003) are not blocked
- Verify all fog nodes are in `config.py`
- Check server logs for TCP connection errors
- Ensure all servers started successfully

### Problem: "Connection refused" in TCP logs

**Solutions:**
- Wait a few seconds after starting servers
- Verify all 4 servers are running
- Check IP addresses in `config.py` for distributed setup
- Disable firewall temporarily for testing

## 📱 Testing with 4 Devices

### Setup:
1. **PC 1:** Run Server 1 (port 5000)
2. **PC 2:** Run Fog Node 2 (port 5001) 
3. **PC 3:** Run Fog Node 3 (port 5002)
4. **PC 4:** Run Fog Node 4 (port 5003)

### Configuration:
1. On each PC, edit `fog_server/config.py`:
   - Replace `localhost` with actual IPs of other PCs
   
2. On each phone, edit `client_flutter/lib/utils/server_api.dart`:
   - Replace `localhost` with IPs of all 4 PCs

### Test:
1. Each phone installs the Flutter app
2. Each phone enters unique phone number
3. All phones should see all 4 locations on map
4. Locations update every 10 seconds

## 🎯 Expected Behavior

### Client Behavior:
- App randomly selects one of 4 servers
- Sends location every 10 seconds
- Receives all client locations in response
- Displays all locations on map

### Server Behavior:
- Receives location from client
- Stores in local database
- Broadcasts to other 3 fog nodes via TCP
- Other nodes receive and store location
- All nodes maintain synchronized database

### Network Traffic:
- HTTP: Client ↔ Server (ports 5000-5003)
- TCP: Server ↔ Fog Nodes (ports 6000-6003)

## 📊 Monitoring

### View Server Logs:
Each server window shows:
- HTTP requests received
- TCP messages sent/received
- Location updates processed

### Example Log Output:
```
[server1] Starting HTTP server on port 5000
[server1] TCP server started on port 6000
[server1] Received location from client client1: (34.728, 10.715)
[server1] Sent update to fog2 at localhost:6001
[fog2] Received location update from server1: client1
```

## 🎓 Learning Points

This project demonstrates:
- **Fog Computing:** Distributed processing at network edge
- **TCP Communication:** Low-level protocol for node synchronization
- **Load Balancing:** Random server selection
- **Data Synchronization:** Maintaining consistent state across nodes
- **Real-time Updates:** 10-second location refresh

## 📝 Notes

- System designed for 4 clients and 4 fog nodes
- Location data stored in memory (lost on restart)
- No authentication (for development only)
- TCP communication not encrypted (for development only)
- For production: Add authentication, encryption, persistent storage

## 🆘 Need Help?

1. Check server logs for error messages
2. Verify all ports are available
3. Test with curl commands first
4. Ensure network connectivity
5. Review `fog_server/README.md` for detailed documentation

