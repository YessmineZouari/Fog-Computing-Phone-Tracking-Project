# 👥 Team Testing Guide - 4 People, 4 Phones

## 📋 Prerequisites

**Each team member needs:**
- ✅ PC with Python 3.7+
- ✅ Smartphone (Android or iOS)
- ✅ Same WiFi network (all PCs and phones on same network)
- ✅ Flutter app installed on phone
- ✅ Firewall allows connections on ports 5000-5003, 6000-6003, 8080

## 🏗️ Setup Options

### Option 1: All Servers on One PC (Easiest for Testing)

**Best for:** Quick testing, demos, development

**Setup:**
1. One PC runs all 4 fog servers (ports 5000-5003)
2. Dashboard runs on same PC (port 8080)
3. All 4 phones connect to that PC's IP address

**Pros:**
- ✅ Simple setup
- ✅ Easy to monitor
- ✅ Dashboard works perfectly

**Cons:**
- ❌ Not realistic distributed fog computing
- ❌ Single point of failure

---

### Option 2: Distributed - One Server Per PC (Realistic)

**Best for:** Real fog computing demonstration

**Setup:**
1. PC 1: Runs Server 1 (port 5000)
2. PC 2: Runs Fog Node 2 (port 5001)
3. PC 3: Runs Fog Node 3 (port 5002)
4. PC 4: Runs Fog Node 4 (port 5003)
5. Dashboard: Run on any PC (or dedicated PC)

**Pros:**
- ✅ True distributed fog computing
- ✅ Realistic deployment
- ✅ Better for demonstration

**Cons:**
- ❌ More complex setup
- ❌ Dashboard needs configuration for multiple IPs

---

## 🚀 Quick Start: Option 1 (All on One PC)

### Step 1: Find Your PC's IP Address

**Windows:**
```bash
ipconfig
# Look for "IPv4 Address" under your WiFi adapter
# Example: 192.168.1.100
```

**Linux/Mac:**
```bash
ifconfig
# Look for inet address under wlan0 or en0
# Example: 192.168.1.100
```

### Step 2: Configure Flutter App

**Edit `client_flutter/lib/utils/server_api.dart`:**

```dart
// Replace with your PC's IP address
static const String SERVER_HOST = "192.168.1.100"; // YOUR PC IP HERE

static List<String> servers = [
  "http://$SERVER_HOST:5000/position", // Server 1
  "http://$SERVER_HOST:5001/position", // Fog Node 2
  "http://$SERVER_HOST:5002/position", // Fog Node 3
  "http://$SERVER_HOST:5003/position", // Fog Node 4
];
```

### Step 3: Start All Servers (On One PC)

```bash
# Terminal 1
python fog_server/run_server1.py

# Terminal 2
python fog_server/run_server2.py

# Terminal 3
python fog_server/run_server3.py

# Terminal 4
python fog_server/run_server4.py

# Terminal 5 (Dashboard)
python fog_server/run_dashboard.py
```

### Step 4: Install Flutter App on Phones

**Option A: Build APK and Install**
```bash
cd client_flutter
flutter build apk
# Transfer APK to phones and install
```

**Option B: Run via USB/Network**
```bash
cd client_flutter
flutter run
# Select your phone when prompted
```

### Step 5: Test!

1. **Open Dashboard:** http://YOUR_PC_IP:8080 (or http://localhost:8080 on the PC)
2. **Open Flutter App on all 4 phones**
3. **Enter different phone numbers** (e.g., 1111, 2222, 3333, 4444)
4. **Click "Start Tracking"** on all phones
5. **Watch Dashboard** - you should see:
   - All 4 locations on map
   - Activity Monitor showing server transitions
   - All nodes synchronized

---

## 🌐 Advanced: Option 2 (Distributed - One Server Per PC)

### Step 1: Get All PC IP Addresses

**Each team member:**
```bash
# Windows
ipconfig

# Linux/Mac
ifconfig
```

**Share IPs with team:**
- PC 1 (Server 1): `192.168.1.100`
- PC 2 (Fog Node 2): `192.168.1.101`
- PC 3 (Fog Node 3): `192.168.1.102`
- PC 4 (Fog Node 4): `192.168.1.103`

### Step 2: Configure Each PC's Server

**PC 1 (Server 1):**
Edit `fog_server/config.py`:
```python
"server1": {
    "fog_nodes": [
        {"id": "fog2", "host": "192.168.1.101", ...},  # PC 2 IP
        {"id": "fog3", "host": "192.168.1.102", ...},  # PC 3 IP
        {"id": "fog4", "host": "192.168.1.103", ...}   # PC 4 IP
    ]
}
```

**PC 2 (Fog Node 2):**
Edit `fog_server/config.py`:
```python
"fog2": {
    "fog_nodes": [
        {"id": "server1", "host": "192.168.1.100", ...},  # PC 1 IP
        {"id": "fog3", "host": "192.168.1.102", ...},     # PC 3 IP
        {"id": "fog4", "host": "192.168.1.103", ...}      # PC 4 IP
    ]
}
```

**PC 3 & PC 4:** Similar configuration

### Step 3: Configure Flutter App

**Edit `client_flutter/lib/utils/server_api.dart`:**

```dart
static List<String> servers = [
  "http://192.168.1.100:5000/position", // PC 1 - Server 1
  "http://192.168.1.101:5001/position", // PC 2 - Fog Node 2
  "http://192.168.1.102:5002/position", // PC 3 - Fog Node 3
  "http://192.168.1.103:5003/position", // PC 4 - Fog Node 4
];
```

### Step 4: Configure Dashboard (If on Different PC)

**Edit `fog_server/admin_dashboard.py`:**

```python
FOG_NODES = [
    {"id": "server1", "name": "Server 1", "http_port": 5000, "tcp_port": 6000, "host": "192.168.1.100"},
    {"id": "fog2", "name": "Fog Node 2", "http_port": 5001, "tcp_port": 6001, "host": "192.168.1.101"},
    {"id": "fog3", "name": "Fog Node 3", "http_port": 5002, "tcp_port": 6002, "host": "192.168.1.102"},
    {"id": "fog4", "name": "Fog Node 4", "http_port": 5003, "tcp_port": 6003, "host": "192.168.1.103"},
]

BASE_URL = "http://"  # Will use host from FOG_NODES
```

### Step 5: Start Servers

**PC 1:**
```bash
python fog_server/run_server1.py
```

**PC 2:**
```bash
python fog_server/run_server2.py
```

**PC 3:**
```bash
python fog_server/run_server3.py
```

**PC 4:**
```bash
python fog_server/run_server4.py
```

**Dashboard (any PC):**
```bash
python fog_server/run_dashboard.py
```

### Step 6: Test!

Same as Option 1, but now servers are distributed!

---

## ✅ Testing Checklist

### Before Testing:
- [ ] All PCs on same WiFi network
- [ ] All PC IPs identified
- [ ] Flutter app configured with correct IPs
- [ ] All fog servers running
- [ ] Dashboard running
- [ ] Firewall allows connections

### During Testing:
- [ ] All 4 phones can connect to servers
- [ ] Dashboard shows all 4 nodes online
- [ ] Locations appear on dashboard map
- [ ] Activity Monitor shows server transitions
- [ ] All nodes synchronized (check sync button)
- [ ] Locations update every 10 seconds

### What to Verify:
1. **Random Server Selection:** Activity Monitor shows different servers receiving requests
2. **TCP Synchronization:** When one server receives, others sync via TCP
3. **All Locations Visible:** Dashboard map shows all 4 phone locations
4. **Real-time Updates:** Locations update every 10 seconds

---

## 🐛 Troubleshooting

### Problem: Phone can't connect to server

**Solutions:**
1. ✅ Verify PC and phone on same WiFi
2. ✅ Check PC IP address is correct in Flutter app
3. ✅ Verify firewall allows connections
4. ✅ Test: Open browser on phone, go to `http://PC_IP:5000/health`
5. ✅ Check server is running: `curl http://localhost:5000/health`

### Problem: Dashboard shows nodes offline

**Solutions:**
1. ✅ Verify all servers are running
2. ✅ Check dashboard configuration (IPs correct)
3. ✅ Test direct connection: `curl http://NODE_IP:PORT/health`
4. ✅ Check firewall on server PCs

### Problem: Locations not syncing

**Solutions:**
1. ✅ Check TCP ports (6000-6003) are open
2. ✅ Verify config.py has correct IPs for other nodes
3. ✅ Check server logs for TCP connection errors
4. ✅ Test: Send location to one server, check others receive it

### Problem: Activity Monitor empty

**Solutions:**
1. ✅ Restart all servers (activity code needs restart)
2. ✅ Check browser console (F12) for errors
3. ✅ Verify `/api/activity` endpoint works: `curl http://localhost:8080/api/activity`

---

## 📊 What You Should See

### Dashboard:
- ✅ 4 node cards, all green (online)
- ✅ Map showing 4 phone locations
- ✅ Activity Monitor with 3 columns:
  - Column 1: Servers receiving from phones
  - Column 2: Servers broadcasting
  - Column 3: Fog nodes receiving sync

### Flutter App:
- ✅ Map showing your location
- ✅ Map showing other team members' locations
- ✅ Locations update every 10 seconds

### Activity Monitor:
- ✅ Random server selection (different servers receiving)
- ✅ TCP broadcasts happening
- ✅ TCP syncs being received

---

## 🎯 Success Criteria

✅ **All 4 phones connected**  
✅ **All 4 servers online**  
✅ **All locations visible on dashboard**  
✅ **Random server selection working**  
✅ **TCP synchronization working**  
✅ **Real-time updates (10 seconds)**  
✅ **Activity Monitor showing all events**

---

## 💡 Tips

1. **Start Simple:** Use Option 1 first, then try Option 2
2. **Test One Phone First:** Verify connection before adding others
3. **Check Logs:** Server terminal shows connection logs
4. **Use Dashboard:** Best way to monitor everything
5. **Same WiFi:** Critical - all devices must be on same network

---

## 📞 Quick Reference

**Default Ports:**
- Server 1: HTTP 5000, TCP 6000
- Fog Node 2: HTTP 5001, TCP 6001
- Fog Node 3: HTTP 5002, TCP 6002
- Fog Node 4: HTTP 5003, TCP 6003
- Dashboard: HTTP 8080

**Key Files:**
- Flutter config: `client_flutter/lib/utils/server_api.dart`
- Server config: `fog_server/config.py`
- Dashboard config: `fog_server/admin_dashboard.py`

Good luck with your team testing! 🚀


