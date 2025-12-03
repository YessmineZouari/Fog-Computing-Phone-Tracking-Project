# 🚀 How to Run the Complete Project

## ⚡ Fastest Method (Windows)

**Just double-click:** `start_all.bat`

This automatically starts:
- ✅ All 4 fog servers
- ✅ Admin dashboard
- ✅ Opens dashboard in browser

Then run Flutter app:
```bash
cd client_flutter
flutter run
```

---

## 📋 Complete Command List

### Setup (One Time)
```bash
# Install Python dependencies
cd fog_server
pip install -r requirements.txt

# Install Flutter dependencies
cd ../client_flutter
flutter pub get
```

### Start Everything

**Option 1: Use Script (Easiest)**
```bash
# Windows
start_all.bat

# Linux/Mac
chmod +x start_all.sh
./start_all.sh
```

**Option 2: Manual Start (6 Terminals)**

**Terminal 1 - Server 1:**
```bash
cd fog_server
python run_server1.py
```

**Terminal 2 - Fog Node 2:**
```bash
cd fog_server
python run_fog2.py
```

**Terminal 3 - Fog Node 3:**
```bash
cd fog_server
python run_fog3.py
```

**Terminal 4 - Fog Node 4:**
```bash
cd fog_server
python run_fog4.py
```

**Terminal 5 - Admin Dashboard:**
```bash
cd fog_server
python run_dashboard.py
```
Open: http://localhost:8080

**Terminal 6 - Flutter App:**
```bash
cd client_flutter
flutter run
```

---

## 🎯 What Each Component Does

| Component | Port | Purpose |
|-----------|------|---------|
| Server 1 | 5000 | Main entry point fog server |
| Fog Node 2 | 5001 | Fog computing node |
| Fog Node 3 | 5002 | Fog computing node |
| Fog Node 4 | 5003 | Fog computing node |
| Dashboard | 8080 | Web admin interface |
| Flutter App | - | Mobile client app |

---

## ✅ Verification Steps

1. **Check Dashboard:** http://localhost:8080
   - All 4 nodes should show "🟢 Online"

2. **Test in Dashboard:**
   - Click "Send Test Location"
   - Click "Check Synchronization"
   - Should show "✅ Synchronized"

3. **Run Flutter App:**
   - Enter phone number
   - Grant location permission
   - See map with your location

---

## 📚 Documentation Files

- `COMPLETE_RUN_GUIDE.md` - Detailed guide with all commands
- `QUICK_START.md` - Quick reference
- `fog_server/DASHBOARD_README.md` - Dashboard documentation
- `fog_server/TESTING_CHECKLIST.md` - Testing guide

---

## 🛑 Stop Everything

**Windows:**
```bash
taskkill /F /IM python.exe
```

**Linux/Mac:**
```bash
./stop_all.sh
# OR
pkill -f "python run_.*\.py"
```

---

**Ready to go! Use `start_all.bat` for fastest startup!** 🚀

