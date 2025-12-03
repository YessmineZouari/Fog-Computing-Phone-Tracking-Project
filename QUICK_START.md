# 🚀 Quick Start - All Commands

## ⚡ Fastest Way (Windows)

**Just double-click:** `start_all.bat`

This will:
- ✅ Start all 4 fog servers
- ✅ Start admin dashboard
- ✅ Open dashboard in browser

Then run Flutter app:
```bash
cd client_flutter
flutter run
```

---

## 📝 Manual Start (Step by Step)

### 1. Install Dependencies (One Time)
```bash
# Backend
cd fog_server
pip install -r requirements.txt

# Flutter
cd ../client_flutter
flutter pub get
```

### 2. Start Fog Servers (4 Terminals)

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

### 3. Start Dashboard (Terminal 5)
```bash
cd fog_server
python run_dashboard.py
```

**Open:** http://localhost:8080

### 4. Run Flutter App (Terminal 6)
```bash
cd client_flutter
flutter run
```

---

## 🎯 All Commands in One Place

```bash
# ============================================
# SETUP (One time)
# ============================================
cd fog_server && pip install -r requirements.txt
cd ../client_flutter && flutter pub get

# ============================================
# START SERVERS (5 terminals)
# ============================================
# Terminal 1
cd fog_server && python run_server1.py

# Terminal 2
cd fog_server && python run_fog2.py

# Terminal 3
cd fog_server && python run_fog3.py

# Terminal 4
cd fog_server && python run_fog4.py

# Terminal 5
cd fog_server && python run_dashboard.py

# ============================================
# RUN APP (Terminal 6)
# ============================================
cd client_flutter && flutter run
```

---

## ✅ Verify Everything Works

1. **Check Dashboard:** http://localhost:8080
   - All 4 nodes should show "🟢 Online"

2. **Test Location:**
   - Click "Send Test Location" in dashboard
   - Click "Check Synchronization"
   - Should show "✅ Synchronized"

3. **Run Flutter App:**
   - Enter phone number
   - Grant location permission
   - See your location on map!

---

## 🛑 Stop Everything

**Windows:**
- Close all terminal windows
- OR: `taskkill /F /IM python.exe`

**Linux/Mac:**
- `./stop_all.sh`
- OR: `pkill -f "python run_.*\.py"`

---

**That's it! See `COMPLETE_RUN_GUIDE.md` for detailed instructions.**

