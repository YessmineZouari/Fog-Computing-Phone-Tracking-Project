# Quick Fog Server Test Guide

## 🚀 Quick Start Test (5 Minutes)

### Step 1: Start All 4 Servers

Open 4 terminal windows:

**Terminal 1:**
```bash
cd fog_server
python run_server1.py
```

**Terminal 2:**
```bash
cd fog_server
python run_fog2.py
```

**Terminal 3:**
```bash
cd fog_server
python run_fog3.py
```

**Terminal 4:**
```bash
cd fog_server
python run_fog4.py
```

**Wait for all to show:**
```
[server1] Starting HTTP server on port 5000
[server1] TCP server started on port 6000
```

### Step 2: Test Health (30 seconds)

Open a new terminal and run:
```bash
curl http://localhost:5000/health
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health
```

**✅ Success if:** All return `{"status": "healthy", ...}`

### Step 3: Test Location Sync (1 minute)

**Send location to Server 1:**
```bash
curl -X POST http://localhost:5000/position \
  -H "Content-Type: application/json" \
  -d '{"id": "test1", "content": {"latitude": 34.728, "longitude": 10.715}}'
```

**Check all servers have it:**
```bash
curl http://localhost:5000/positions
curl http://localhost:5001/positions
curl http://localhost:5002/positions
curl http://localhost:5003/positions
```

**✅ Success if:** All 4 servers return the same location data

**Check Server Logs:**
- Server 1: Should show "Received location from client"
- Fog Nodes 2, 3, 4: Should show "Received location update from server1"

### Step 4: Test Random Server Selection (1 minute)

**Send to Fog Node 3:**
```bash
curl -X POST http://localhost:5002/position \
  -H "Content-Type: application/json" \
  -d '{"id": "test2", "content": {"latitude": 34.730, "longitude": 10.720}}'
```

**Check all servers:**
```bash
curl http://localhost:5000/positions
```

**✅ Success if:** All servers now have both test1 and test2

## ✅ What to Verify

### 1. All Servers Running
- [ ] Server 1 on port 5000
- [ ] Fog Node 2 on port 5001
- [ ] Fog Node 3 on port 5002
- [ ] Fog Node 4 on port 5003

### 2. TCP Communication Working
- [ ] Server logs show "Sent update to fog2/fog3/fog4"
- [ ] Fog node logs show "Received location update"
- [ ] No "Connection refused" errors

### 3. Data Synchronization
- [ ] Location sent to Server 1 appears on all servers
- [ ] Location sent to Fog Node 3 appears on all servers
- [ ] All servers return identical data

### 4. HTTP Endpoints Working
- [ ] `/health` returns status
- [ ] `/position` accepts POST requests
- [ ] `/positions` returns all locations

## ❌ Common Problems

### Problem: "Connection refused"
**Fix:** Make sure all 4 servers are running

### Problem: Location not syncing
**Fix:** Check TCP ports (6000-6003) not blocked by firewall

### Problem: Server won't start
**Fix:** Check if port already in use: `netstat -ano | findstr :5000`

## 🎯 Success = Ready for Flutter App

If all tests pass:
- ✅ Backend is working correctly
- ✅ Ready to connect Flutter app
- ✅ Fog computing architecture functioning

Now you can run the Flutter app and it will connect to these servers!

