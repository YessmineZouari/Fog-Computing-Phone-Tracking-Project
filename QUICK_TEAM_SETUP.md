# ⚡ Quick Team Setup - 5 Minutes

## 🎯 For 4 People Testing with Real Phones

### Option A: All Servers on One PC (Recommended for First Test)

**1. Find PC IP Address:**
```bash
# Windows
ipconfig
# Look for IPv4 Address (e.g., 192.168.1.100)

# Linux/Mac
ifconfig
# Look for inet (e.g., 192.168.1.100)
```

**2. Update Flutter App:**
Edit `client_flutter/lib/utils/server_api.dart`:
```dart
static const String SERVER_HOST = "192.168.1.100"; // YOUR PC IP
```

**3. Start Everything (On One PC):**
```bash
# Terminal 1
python fog_server/run_server1.py

# Terminal 2
python fog_server/run_server2.py

# Terminal 3
python fog_server/run_server3.py

# Terminal 4
python fog_server/run_server4.py

# Terminal 5
python fog_server/run_dashboard.py
```

**4. Install App on Phones:**
```bash
cd client_flutter
flutter build apk
# Install APK on all 4 phones
```

**5. Test:**
- Open dashboard: http://localhost:8080 (on PC) or http://PC_IP:8080 (from phone browser)
- Open app on all phones
- Enter different phone numbers
- Click "Start Tracking"
- Watch dashboard!

---

### Option B: Distributed (One Server Per PC)

**1. Get All PC IPs:**
- PC 1: `192.168.1.100`
- PC 2: `192.168.1.101`
- PC 3: `192.168.1.102`
- PC 4: `192.168.1.103`

**2. Configure Each PC:**

**PC 1 (Server 1):** Edit `fog_server/config.py`:
```python
"server1": {
    "fog_nodes": [
        {"id": "fog2", "host": "192.168.1.101", ...},
        {"id": "fog3", "host": "192.168.1.102", ...},
        {"id": "fog4", "host": "192.168.1.103", ...}
    ]
}
```

**PC 2, 3, 4:** Similar - update with correct IPs

**3. Configure Dashboard:** Edit `fog_server/admin_dashboard.py`:
```python
FOG_NODES = [
    {"id": "server1", "name": "Server 1", "http_port": 5000, "tcp_port": 6000, "host": "192.168.1.100"},
    {"id": "fog2", "name": "Fog Node 2", "http_port": 5001, "tcp_port": 6001, "host": "192.168.1.101"},
    {"id": "fog3", "name": "Fog Node 3", "http_port": 5002, "tcp_port": 6002, "host": "192.168.1.102"},
    {"id": "fog4", "name": "Fog Node 4", "http_port": 5003, "tcp_port": 6003, "host": "192.168.1.103"},
]
```

**4. Configure Flutter App:** Edit `client_flutter/lib/utils/server_api.dart`:
```dart
static List<String> servers = [
  "http://192.168.1.100:5000/position",
  "http://192.168.1.101:5001/position",
  "http://192.168.1.102:5002/position",
  "http://192.168.1.103:5003/position",
];
```

**5. Start Servers:**
- Each PC runs its own server
- One PC runs dashboard

**6. Test!**

---

## ✅ Checklist

- [ ] All devices on same WiFi
- [ ] PC IP addresses identified
- [ ] Flutter app configured
- [ ] All servers running
- [ ] Dashboard running
- [ ] Firewall allows connections
- [ ] App installed on all phones

## 🐛 Quick Fixes

**Can't connect?**
- Check WiFi (same network)
- Check IP address in app
- Check firewall
- Test: `curl http://PC_IP:5000/health`

**Dashboard shows offline?**
- Check servers running
- Check dashboard config (IPs)
- Test direct: `curl http://NODE_IP:PORT/health`

See `TEAM_TESTING_GUIDE.md` for detailed instructions!


