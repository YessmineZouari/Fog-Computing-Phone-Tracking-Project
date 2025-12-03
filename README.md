# Fog Computing Phone Tracking Project

A distributed fog computing system for real-time phone location tracking.

## Project Overview

This project implements a fog computing architecture where:
- **4 Flutter mobile apps** send GPS locations every 10 seconds
- **4 Flask servers** (fog nodes) receive and synchronize location data via TCP
- Clients randomly select any of the 4 servers
- All servers maintain synchronized location database
- Each client sees all other clients' positions on a map

## Quick Start

### Backend Setup

1. **Install Python dependencies:**
   ```bash
   cd fog_server
   pip install -r requirements.txt
   ```

2. **Start all 4 servers (4 separate terminals):**
   ```bash
   # Terminal 1
   python run_server1.py
   
   # Terminal 2
   python run_fog2.py
   
   # Terminal 3
   python run_fog3.py
   
   # Terminal 4
   python run_fog4.py
   ```

### Flutter Client Setup

1. **Install Flutter dependencies:**
   ```bash
   cd client_flutter
   flutter pub get
   ```

2. **Run on device:**
   ```bash
   flutter run
   ```

## Detailed Documentation

See [fog_server/README.md](fog_server/README.md) for complete setup, testing, and troubleshooting instructions.

## Architecture

```
Client (Flutter) → Random Server (HTTP POST)
                        ↓
              TCP Broadcast → Other Fog Nodes
                        ↓
              All Nodes Synchronized
                        ↓
Client (Flutter) ← HTTP Response (All Locations)
```

## Team Deployment

### Option 1: Single PC (Development)
- Run all 4 servers on one PC with different ports
- Use `localhost` in Flutter app

### Option 2: Distributed (4 PCs)
- Each team member runs one server
- Update IPs in `fog_server/config.py` and `client_flutter/lib/utils/server_api.dart`
- Ensure all PCs are on same network

## Features

- ✅ Random server selection by clients
- ✅ TCP synchronization between fog nodes
- ✅ Real-time location updates (10 seconds)
- ✅ Map visualization of all clients
- ✅ Distributed fog computing architecture

## Requirements

- Python 3.8+
- Flask 3.0.0
- Flutter SDK
- 4 smartphones or emulators

## 🌐 Internet Access Setup (Localtunnel)

To allow phones on **different Wi-Fi networks** to connect:

### Step 1: Start Fog Servers
```bash
cd fog_server
# Terminal 1 - Server 1 (API)
python run_server1.py

# Terminal 2 - Dashboard (optional, for remote dashboard access)
python run_dashboard.py
```
**Verify they're running:**
- API: `http://localhost:5000/health` → Should return JSON
- Dashboard: `http://localhost:8080` → Should show dashboard

### Step 2: Install Localtunnel (one time)
```bash
npm install -g localtunnel
```

### Step 3: Create Tunnels (2 terminals)

**Terminal 3 - API Tunnel (required for app):**
```bash
lt --port 5000 --subdomain fogdemo
```
**Output:** `your url is: https://fogdemo.loca.lt`

**Terminal 4 - Dashboard Tunnel (optional, for remote dashboard):**
```bash
lt --port 8080 --subdomain fogdashboard
```
**Output:** `your url is: https://fogdashboard.loca.lt`

**Important:** Keep both tunnel terminals open!

### Step 4: Test Tunnel URLs
**Before updating code**, test in browser:

**API Tunnel:**
- `https://fogdemo.loca.lt/health` → Should return same JSON as `localhost:5000/health`
- If you get "Not Found", ## Simple Run Guide - All You Need

### 1. First time only (install dependencies)

```bash
# Backend
cd fog_server
pip install -r requirements.txt

# Flutter
cd ../client_flutter
flutter pub get
```

### 2. Every time you start the system (6 terminals)

#### Terminal 1 – Server 1
```bash
cd fog_server
python run_server1.py
```

#### Terminal 2 – Fog 2
```bash
cd fog_server
python run_fog2.py
```

#### Terminal 3 – Fog 3
```bash
cd fog_server
python run_fog3.py
```

#### Terminal 4 – Fog 4
```bash
cd fog_server
python run_fog4.py
```

#### Terminal 5 – Admin dashboard
```bash
cd fog_server
python run_dashboard.py
```

Then open dashboard in a browser:

```text
http://localhost:8080
```

#### Terminal 6 – Flutter app (local Wi‑Fi mode)
```bash
cd client_flutter
flutter run
```

### 3. Optional: expose to internet with localtunnel

In a new terminal (while fog servers are running):

```bash
# Expose dashboard (optional)
lt --port 8080

# Expose Server 1 API (required for friends on other Wi‑Fi / 4G)
lt --port 5000 --subdomain fogdemo
```

Then in `client_flutter/lib/utils/server_api.dart` set:

```dart
static List<String> servers = [
  "https://fogdemo.loca.lt/position", // use the URL printed by lt
];
```
to see the password : https://loca.lt/mytunnelpassword

Rebuild and reinstall the APK:

```bash
cd client_flutter
flutter clean
flutter pub get
flutter build apk --release
```

Now friends on any network can use the app as long as:

- Your fog servers are running.
- The `lt --port 5000` tunnel is running.




**Dashboard Tunnel:**
- `https://fogdashboard.loca.lt` → Should show admin dashboard
- Same as `localhost:8080` but accessible from anywhere

### Step 5: Update Flutter App
Edit `client_flutter/lib/utils/server_api.dart`:
```dart
static List<String> servers = [
  "https://fogdemo.loca.lt/position", // Use EXACT URL from API tunnel
];
```

### Step 6: Rebuild APK
```bash
cd client_flutter
flutter clean
flutter pub get
flutter build apk --release
```

### Step 7: Share Dashboard URL (Optional)
If you created dashboard tunnel, share `https://fogdashboard.loca.lt` with your team to access dashboard remotely.

## 🛠️ Troubleshooting

### "Not Found" Error with Tunnel

**Problem:** Getting "Not Found" when accessing `https://fogdemo.loca.lt/health`

**Step-by-step fix:**

1. **Verify fog server is running:**
   ```bash
   # Test local server directly
   curl http://localhost:5000/health
   # Should return: {"status": "healthy", "node_id": "server1", ...}
   ```
   - If this fails → Start `python run_server1.py` first!

2. **Verify tunnel is running:**
   - Check terminal where you ran `lt --port 5000`
   - Should show: `your url is: https://fogdemo.loca.lt`
   - If tunnel closed/errored → Restart it

3. **Test tunnel URL in browser:**
   - Open: `https://fogdemo.loca.lt/health`
   - Should return **same JSON** as `localhost:5000/health`
   - If "Not Found" → Tunnel isn't forwarding correctly

4. **Check tunnel connection:**
   - Tunnel terminal should show connection logs
   - If you see "connection refused" → Server not running on port 5000
   - If you see firewall errors → Check Windows firewall

5. **Verify URL in code:**
   - In `server_api.dart`, URL must end with `/position`
   - ✅ Correct: `"https://fogdemo.loca.lt/position"`
   - ❌ Wrong: `"https://fogdemo.loca.lt"` (missing `/position`)

6. **Common fixes:**
   - **Server not running:** Start `python run_server1.py` first
   - **Wrong port:** Tunnel must point to port 5000 (where fog server runs)
   - **Tunnel stopped:** Restart `lt --port 5000 --subdomain fogdemo`
   - **Firewall blocking:** See firewall fix below
   - **URL mismatch:** Use EXACT URL printed by localtunnel

### Firewall Issues (Connection Refused)

**Problem:** Tunnel shows "connection refused: localtunnel.me" error

**Solution - Windows Firewall:**

1. **Allow Node.js through firewall:**
   - Open Windows Defender Firewall
   - Click "Allow an app or feature through Windows Defender Firewall"
   - Find "Node.js" and check both "Private" and "Public"
   - If not listed, click "Allow another app" → Browse → Find Node.js (usually in `C:\Program Files\nodejs\node.exe`)
   - Click OK

2. **Allow Python through firewall:**
   - Same process, but find Python executable
   - Usually in: `C:\Users\YourName\AppData\Local\Programs\Python\Python3XX\python.exe`

3. **Allow ports manually:**
   - Windows Defender Firewall → Advanced Settings
   - Inbound Rules → New Rule
   - Port → TCP → Specific ports: `5000, 8080`
   - Allow connection → Apply to all profiles → Name: "Fog Server Ports"

4. **Alternative - Temporarily disable firewall (testing only):**
   - Windows Security → Firewall & network protection
   - Turn off for testing (NOT recommended for production)

5. **Restart tunnels after firewall changes:**
   ```bash
   # Close old tunnels (Ctrl+C)
   # Restart:
   lt --port 5000 --subdomain fogdemo
   lt --port 8080 --subdomain fogdashboard
   ```

### Phone Can't Connect (Local Network)

**For local Wi-Fi testing (same network):**

1. **Find your PC IP:**
   ```bash
   # Windows
   ipconfig
   # Look for: IPv4 Address = 10.221.250.246 (or similar)
   ```

2. **Update Flutter app:**
   Edit `client_flutter/lib/utils/server_api.dart`:
   ```dart
   static const String SERVER_HOST = "10.221.250.246"; // Your PC IP
   
   static List<String> servers = [
     "http://$SERVER_HOST:5000/position",
     "http://$SERVER_HOST:5001/position",
     "http://$SERVER_HOST:5002/position",
     "http://$SERVER_HOST:5003/position",
   ];
   ```

3. **Test from phone browser:**
   - Open: `http://10.221.250.246:5000/health`
   - Should return JSON
   - If fails → Check firewall, same Wi-Fi network

4. **Rebuild APK:**
   ```bash
   cd client_flutter
   flutter clean
   flutter pub get
   flutter build apk --release
   ```

### Dashboard Shows Nodes Offline
- ✅ Verify all 4 servers running (4 terminals)
- ✅ Check dashboard config
- ✅ Test: `curl http://localhost:5000/health`

### Locations Not Syncing
- ✅ Check TCP ports open (6000-6003)
- ✅ Verify `config.py` has correct IPs
- ✅ Check server logs for errors

## License

This project is for educational purposes.

