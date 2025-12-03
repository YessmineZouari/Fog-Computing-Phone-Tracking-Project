# 🔄 How to Restart Servers for Activity Monitor

## ⚠️ Important: Activity Monitor Requires Server Restart

The activity monitoring feature was added recently. **You MUST restart all fog servers** for it to work!

## 📋 Step-by-Step Restart Instructions

### Option 1: Using Start Script (Easiest)

1. **Stop all running servers:**
   - Press `Ctrl+C` in each terminal window running a server
   - Or close all terminal windows

2. **Start all servers again:**
   ```bash
   # Windows
   start_all.bat
   
   # Linux/Mac
   ./start_all.sh
   ```

3. **Start dashboard:**
   ```bash
   python run_dashboard.py
   ```

### Option 2: Manual Restart

1. **Stop all servers** (Ctrl+C in each terminal)

2. **Start each server in separate terminals:**
   ```bash
   # Terminal 1
   python run_server1.py
   
   # Terminal 2
   python run_server2.py
   
   # Terminal 3
   python run_server3.py
   
   # Terminal 4
   python run_server4.py
   ```

3. **Start dashboard:**
   ```bash
   python run_dashboard.py
   ```

## ✅ Verify Activity Monitor is Working

### Test 1: Check Activity Endpoints
```bash
python test_activity.py
```

You should see:
```
✅ server1 (port 5000): 0 activities
✅ fog2 (port 5001): 0 activities
✅ fog3 (port 5002): 0 activities
✅ fog4 (port 5003): 0 activities
✅ Dashboard API: 0 total activities from all nodes
```

### Test 2: Send Test Location
1. Open dashboard: http://localhost:8080
2. Go to "Test Tools" section
3. Click "Send Test Location"
4. Check "Activity Monitor" section - you should see activity!

### Test 3: Use Flutter App
1. Run your Flutter app
2. Enter phone number and click "Start Tracking"
3. Watch the Activity Monitor in dashboard
4. You should see:
   - 📥 HTTP received events
   - 📤 TCP sent events
   - 🔄 TCP received events

## 🐛 Troubleshooting

### Problem: "No activity yet" message persists

**Solution:**
1. ✅ Make sure all 4 fog servers are running
2. ✅ Make sure dashboard is running
3. ✅ Restart all servers (they need restart to load activity code)
4. ✅ Check browser console (F12) for JavaScript errors
5. ✅ Test activity endpoint: `python test_activity.py`

### Problem: Activity endpoint returns 404

**Solution:**
- The server is not running OR
- The server was started before activity code was added
- **Fix:** Restart the server

### Problem: Dashboard shows "Waiting for client connections"

**Solution:**
1. Make sure your Flutter app is sending data
2. Check Flutter console for connection errors
3. Verify server IP in `server_api.dart` is correct
4. Test with dashboard "Send Test Location" button first

## 📊 What You Should See

Once working, the Activity Monitor will show:

```
📥 Server 1 - http_received (2:30:15 PM)
   Received location from client 123456
   Client: 123456 | Lat: 37.421998, Lng: -122.084

📤 Server 1 - tcp_sent (2:30:15 PM)
   Broadcasting location to 3 fog nodes
   → Nodes: fog2, fog3, fog4

🔄 Fog Node 2 - tcp_received (2:30:15 PM)
   Received location sync from fog network
   Client: 123456 | Lat: 37.421998, Lng: -122.084
```

## 🎯 Quick Checklist

- [ ] All 4 fog servers restarted
- [ ] Dashboard restarted
- [ ] `test_activity.py` shows all servers online
- [ ] Flutter app is running and sending data
- [ ] Activity Monitor shows events

## 💡 Pro Tip

If activity monitor still doesn't work after restart:
1. Check browser console (F12 → Console tab)
2. Look for JavaScript errors
3. Check network tab to see if `/api/activity` is being called
4. Verify the response from `/api/activity` endpoint

