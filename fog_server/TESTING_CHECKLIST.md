# Fog Computing Backend - Testing Checklist

## ✅ Pre-Testing Setup

### 1. Install Python Dependencies
```bash
cd fog_server
pip install -r requirements.txt
```

**Check:**
- ✅ Flask installed
- ✅ flask-cors installed
- ✅ No import errors

### 2. Verify All 4 Servers Can Start

**Test each server individually:**

**Terminal 1 - Server 1:**
```bash
cd fog_server
python run_server1.py
```
**Expected Output:**
```
[server1] Starting HTTP server on port 5000
[server1] TCP server started on port 6000
[server1] Fog nodes: ['fog2', 'fog3', 'fog4']
 * Running on http://0.0.0.0:5000
```

**Terminal 2 - Fog Node 2:**
```bash
python run_fog2.py
```
**Expected:** Similar output but port 5001 and TCP 6001

**Terminal 3 - Fog Node 3:**
```bash
python run_fog3.py
```
**Expected:** Port 5002 and TCP 6002

**Terminal 4 - Fog Node 4:**
```bash
python run_fog4.py
```
**Expected:** Port 5003 and TCP 6003

## 🧪 Testing Checklist

### Test 1: Health Check (All Servers)

**Test each server:**
```bash
curl http://localhost:5000/health
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health
```

**Expected Response:**
```json
{
  "status": "healthy",
  "node_id": "server1",
  "location_count": 0
}
```

**Check:**
- ✅ All 4 servers respond with status 200
- ✅ Each shows correct node_id
- ✅ location_count starts at 0

### Test 2: Send Location to Server 1

```bash
curl -X POST http://localhost:5000/position \
  -H "Content-Type: application/json" \
  -d '{"id": "client1", "content": {"latitude": 34.728, "longitude": 10.715}}'
```

**Expected:**
- ✅ Server 1 logs: `[server1] Received location from client client1`
- ✅ Server 1 logs: `[server1] Sent update to fog2 at localhost:6001`
- ✅ Returns JSON array with client1 location

**Check Server Logs:**
- Server 1: Should show "Received location from client"
- Server 1: Should show "Sent update to fog2", "fog3", "fog4"
- Fog Node 2: Should show "Received location update from server1: client1"
- Fog Node 3: Should show "Received location update from server1: client1"
- Fog Node 4: Should show "Received location update from server1: client1"

### Test 3: Verify Fog Synchronization

**After Test 2, check all servers have the location:**

```bash
curl http://localhost:5000/positions
curl http://localhost:5001/positions
curl http://localhost:5002/positions
curl http://localhost:5003/positions
```

**Expected:**
- ✅ All 4 servers return the same location data
- ✅ All show client1 with coordinates (34.728, 10.715)
- ✅ location_count = 1 on all servers

**Check:**
- ✅ Server 1 has client1
- ✅ Fog Node 2 has client1
- ✅ Fog Node 3 has client1
- ✅ Fog Node 4 has client1

### Test 4: Send Location to Different Server (Fog Node 3)

```bash
curl -X POST http://localhost:5002/position \
  -H "Content-Type: application/json" \
  -d '{"id": "client2", "content": {"latitude": 34.730, "longitude": 10.720}}'
```

**Expected:**
- ✅ Fog Node 3 receives client2
- ✅ Fog Node 3 broadcasts to Server 1, Fog 2, Fog 4
- ✅ All servers now have both client1 and client2

**Check All Servers:**
```bash
curl http://localhost:5000/positions
curl http://localhost:5001/positions
curl http://localhost:5002/positions
curl http://localhost:5003/positions
```

**Expected:**
- ✅ All servers show 2 locations (client1 and client2)
- ✅ All have same data

### Test 5: Random Server Selection (Simulate Client Behavior)

**Send to random servers multiple times:**

```bash
# Send to random server (any of 4)
curl -X POST http://localhost:5001/position \
  -H "Content-Type: application/json" \
  -d '{"id": "client3", "content": {"latitude": 34.732, "longitude": 10.725}}'

curl -X POST http://localhost:5003/position \
  -H "Content-Type: application/json" \
  -d '{"id": "client4", "content": {"latitude": 34.734, "longitude": 10.730}}'
```

**Check:**
- ✅ All servers receive all 4 client locations
- ✅ TCP synchronization works regardless of which server receives data
- ✅ All servers have identical location database

### Test 6: TCP Communication Verification

**Check TCP ports are listening:**
```bash
# Windows
netstat -ano | findstr :6000
netstat -ano | findstr :6001
netstat -ano | findstr :6002
netstat -ano | findstr :6003

# Linux/Mac
netstat -an | grep :6000
```

**Expected:**
- ✅ All 4 TCP ports (6000-6003) are listening
- ✅ Connections can be established

### Test 7: Concurrent Requests

**Send multiple locations simultaneously:**

```bash
# Send 4 requests at once
curl -X POST http://localhost:5000/position -H "Content-Type: application/json" -d '{"id": "test1", "content": {"latitude": 1.0, "longitude": 1.0}}' &
curl -X POST http://localhost:5001/position -H "Content-Type: application/json" -d '{"id": "test2", "content": {"latitude": 2.0, "longitude": 2.0}}' &
curl -X POST http://localhost:5002/position -H "Content-Type: application/json" -d '{"id": "test3", "content": {"latitude": 3.0, "longitude": 3.0}}' &
curl -X POST http://localhost:5003/position -H "Content-Type: application/json" -d '{"id": "test4", "content": {"latitude": 4.0, "longitude": 4.0}}' &
```

**Check:**
- ✅ All servers handle concurrent requests
- ✅ All locations synchronized across all nodes
- ✅ No crashes or errors

## 🔍 What to Check in Server Logs

### Good Logs (Everything Working):
```
[server1] Starting HTTP server on port 5000
[server1] TCP server started on port 6000
[server1] Received location from client client1: (34.728, 10.715)
[server1] Sent update to fog2 at localhost:6001
[fog2] Received location update from server1: client1
[fog2] Synced location from fog network: client1
```

### Bad Logs (Issues):
```
[server1] Connection refused to fog2 at localhost:6001
[server1] Error sending to fog2: [Errno 111] Connection refused
[fog2] Error handling client: ...
```

## ❌ Common Issues & Solutions

### Issue 1: "Connection refused" in TCP logs
**Problem:** Fog nodes can't connect to each other

**Solutions:**
- ✅ Check all 4 servers are running
- ✅ Verify TCP ports (6000-6003) are not blocked by firewall
- ✅ Check IP addresses in config.py (should be localhost for single PC)

### Issue 2: Locations not syncing
**Problem:** One server has location but others don't

**Solutions:**
- ✅ Check TCP server logs for connection errors
- ✅ Verify all fog nodes are in each other's configuration
- ✅ Check TCP ports match in config.py

### Issue 3: Server crashes on startup
**Problem:** Server fails to start

**Solutions:**
- ✅ Check if port is already in use: `netstat -ano | findstr :5000`
- ✅ Verify Python dependencies installed: `pip install -r requirements.txt`
- ✅ Check for syntax errors in Python files

### Issue 4: "Address already in use"
**Problem:** Port is occupied

**Solutions:**
```bash
# Find process using port
netstat -ano | findstr :5000

# Kill process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

## ✅ Success Criteria

### All Tests Pass When:
1. ✅ All 4 servers start without errors
2. ✅ Health checks return 200 OK
3. ✅ Location sent to any server appears on all servers
4. ✅ TCP synchronization works (check logs)
5. ✅ All servers maintain identical location database
6. ✅ Concurrent requests handled properly
7. ✅ No crashes or connection errors

## 📊 Expected Behavior Summary

**When client sends location to Server 1:**
1. Server 1 receives HTTP POST
2. Server 1 stores location locally
3. Server 1 broadcasts via TCP to Fog 2, 3, 4
4. Fog Nodes 2, 3, 4 receive TCP message
5. Fog Nodes 2, 3, 4 store location locally
6. All 4 servers now have same location

**When client queries any server:**
- All servers return identical location data
- No matter which server receives the request
- Data is synchronized via TCP

## 🎯 Quick Test Script

Save as `test_fog_servers.sh` (Linux/Mac) or `test_fog_servers.bat` (Windows):

```bash
# Test all servers health
echo "Testing Server 1..."
curl http://localhost:5000/health
echo "\nTesting Fog Node 2..."
curl http://localhost:5001/health
echo "\nTesting Fog Node 3..."
curl http://localhost:5002/health
echo "\nTesting Fog Node 4..."
curl http://localhost:5003/health

# Send test location
echo "\nSending test location..."
curl -X POST http://localhost:5000/position \
  -H "Content-Type: application/json" \
  -d '{"id": "test", "content": {"latitude": 34.728, "longitude": 10.715}}'

# Verify all servers have it
echo "\nChecking all servers..."
curl http://localhost:5000/positions
curl http://localhost:5001/positions
curl http://localhost:5002/positions
curl http://localhost:5003/positions
```

Run this after starting all 4 servers to verify everything works!

