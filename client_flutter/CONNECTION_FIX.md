# Fix: App Not Connecting to Servers

## Problem
Flutter app doesn't show locations in dashboard - app can't connect to backend servers.

## Root Cause
The app uses `localhost` which doesn't work on:
- ❌ Android Emulator (localhost = emulator itself, not your PC)
- ❌ Physical Android Device (localhost = device itself, not your PC)

## ✅ Solution

### For Android Emulator (Most Common)

The code is already fixed to use `10.0.2.2` which is the special IP that Android emulator uses to access the host PC.

**Just make sure:**
1. All 4 fog servers are running on your PC
2. Servers are listening on `0.0.0.0` (they are by default)
3. No firewall blocking ports 5000-5003

### For Physical Device

**Step 1: Find Your PC's IP Address**

**Windows:**
```bash
ipconfig
# Look for "IPv4 Address" under your network adapter
# Example: 192.168.1.100
```

**Linux/Mac:**
```bash
ifconfig
# OR
ip addr show
# Look for inet address (usually 192.168.x.x)
```

**Step 2: Update Flutter App**

Edit `client_flutter/lib/utils/server_api.dart`:

```dart
// Change this line:
static const String SERVER_HOST = "10.0.2.2"; // Android emulator

// To your PC's IP:
static const String SERVER_HOST = "192.168.1.100"; // REPLACE WITH YOUR IP
```

**Step 3: Rebuild App**
```bash
cd client_flutter
flutter clean
flutter run
```

**Step 4: Ensure Same Network**
- Phone and PC must be on same WiFi network
- Firewall must allow ports 5000-5003

## 🔍 Debugging Steps

### 1. Check Flutter Console Logs

When you open the app and it tries to send location, you should see:

```
📤 Sending location to: http://10.0.2.2:5000/position
📤 Payload: {id: ..., content: {latitude: ..., longitude: ...}}
📥 Response status: 200
✅ Received X locations from server
```

**If you see errors:**
- `Connection refused` → Servers not running
- `Timeout` → Wrong IP address or firewall blocking
- `Network is unreachable` → Wrong IP or not on same network

### 2. Test Server Connection from Device

**On Android Emulator:**
```bash
# In Android Studio terminal or adb shell
adb shell
curl http://10.0.2.2:5000/health
```

**On Physical Device:**
- Use a browser app or network tool
- Try: `http://YOUR_PC_IP:5000/health`
- Should return JSON with status

### 3. Check Server Logs

When app sends location, you should see in server terminal:

```
[server1] Received location from client client_id: (lat, lng)
[server1] Sent update to fog2 at localhost:6001
```

**If you don't see this:**
- App is not reaching the server
- Check IP address in app
- Check firewall settings

### 4. Test with Dashboard

1. Open dashboard: http://localhost:8080
2. Click "Send Test Location"
3. Check if it appears
4. If dashboard works but app doesn't → IP address issue

## 🛠️ Quick Fixes

### Fix 1: Verify Server IP

**Check what IP your servers are using:**
```bash
# Windows
ipconfig

# Look for your active network adapter
# Use the IPv4 address (e.g., 192.168.1.100)
```

### Fix 2: Update server_api.dart

**For Android Emulator (default - already set):**
```dart
static const String SERVER_HOST = "10.0.2.2";
```

**For Physical Device:**
```dart
static const String SERVER_HOST = "192.168.1.100"; // Your PC IP
```

### Fix 3: Check Firewall

**Windows Firewall:**
1. Windows Security → Firewall
2. Allow an app → Python
3. Or allow ports 5000-5003

**Or temporarily disable firewall to test**

### Fix 4: Verify Servers Are Running

```bash
# Test from PC
curl http://localhost:5000/health
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health
```

All should return JSON.

## 📱 Testing Checklist

- [ ] All 4 fog servers running
- [ ] Dashboard shows all nodes online
- [ ] Flutter app uses correct IP (10.0.2.2 for emulator)
- [ ] Console shows "📤 Sending location" messages
- [ ] Console shows "✅ Received X locations"
- [ ] Server logs show "Received location from client"
- [ ] Dashboard shows location after sending

## 🎯 Expected Behavior

**When app sends location:**
1. Flutter console: "📤 Sending location to: http://..."
2. Server console: "[server1] Received location from client..."
3. Dashboard: Location appears in "All Locations" panel
4. Dashboard: Node status shows location_count > 0

**If any step fails, check the error message!**

## 💡 Pro Tips

1. **Use Dashboard First:** Test with dashboard to verify servers work
2. **Check Console:** Flutter console shows detailed connection info
3. **Start Simple:** Use Android emulator first (10.0.2.2)
4. **Same Network:** Physical device must be on same WiFi as PC

## 🔧 Still Not Working?

1. **Check Flutter console** for error messages
2. **Check server logs** for received requests
3. **Test with curl** from device/emulator
4. **Verify IP address** is correct
5. **Check firewall** isn't blocking

The app now has detailed logging - check the console output to see exactly what's happening!

