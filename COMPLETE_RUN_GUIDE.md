# Complete Project Run Guide - All Commands

## 🚀 Quick Start (All Commands)

### Prerequisites Check
```bash
# Check Python version (need 3.8+)
python --version

# Check Flutter installed
flutter --version

# Check if ports are available
netstat -ano | findstr :5000
netstat -ano | findstr :5001
netstat -ano | findstr :5002
netstat -ano | findstr :5003
netstat -ano | findstr :8080
```

---

## 📦 Step 1: Install Dependencies

### Backend (Python)
```bash
cd fog_server
pip install -r requirements.txt
```

### Flutter App
```bash
cd client_flutter
flutter pub get
```

---

## 🌫️ Step 2: Start All Fog Servers (4 Terminals)

You need **4 separate terminal windows** for the fog servers.

### Terminal 1 - Server 1
```bash
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_server1.py
```

**Expected Output:**
```
[server1] Starting HTTP server on port 5000
[server1] TCP server started on port 6000
[server1] Fog nodes: ['fog2', 'fog3', 'fog4']
 * Running on http://0.0.0.0:5000
```

### Terminal 2 - Fog Node 2
```bash
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_fog2.py
```

**Expected Output:**
```
[fog2] Starting HTTP server on port 5001
[fog2] TCP server started on port 6001
```

### Terminal 3 - Fog Node 3
```bash
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_fog3.py
```

**Expected Output:**
```
[fog3] Starting HTTP server on port 5002
[fog3] TCP server started on port 6002
```

### Terminal 4 - Fog Node 4
```bash
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_fog4.py
```

**Expected Output:**
```
[fog4] Starting HTTP server on port 5003
[fog4] TCP server started on port 6003
```

---

## 📊 Step 3: Start Admin Dashboard (Terminal 5)

### Terminal 5 - Admin Dashboard
```bash
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_dashboard.py
```

**Expected Output:**
```
============================================================
🌫️  Fog Computing Admin Dashboard
============================================================
📊 Dashboard URL: http://localhost:8080
🔍 Make sure all 4 fog servers are running first!
============================================================

 * Running on http://0.0.0.0:8080
```

**Then open browser:** `http://localhost:8080`

---

## 📱 Step 4: Run Flutter App (Terminal 6)

### Terminal 6 - Flutter App
```bash
cd C:\Users\RAMI\Projet_Fog\client_flutter
flutter run
```

**Or if you have device selected:**
```bash
flutter run -d <device-id>
```

**To see available devices:**
```bash
flutter devices
```

---

## 🎯 Complete Command Summary

### All Commands in Order:

```bash
# ============================================
# 1. INSTALL DEPENDENCIES (One time setup)
# ============================================

# Backend
cd C:\Users\RAMI\Projet_Fog\fog_server
pip install -r requirements.txt

# Flutter
cd C:\Users\RAMI\Projet_Fog\client_flutter
flutter pub get

# ============================================
# 2. START FOG SERVERS (4 terminals)
# ============================================

# Terminal 1
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_server1.py

# Terminal 2
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_fog2.py

# Terminal 3
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_fog3.py

# Terminal 4
cd C:\Users\RAMI\Projet_Fog\fog_server
python run_fog4.py

# ============================================
# 3. START ADMIN DASHBOARD (Terminal 5)
# ============================================

cd C:\Users\RAMI\Projet_Fog\fog_server
python run_dashboard.py

# Open browser: http://localhost:8080

# ============================================
# 4. RUN FLUTTER APP (Terminal 6)
# ============================================

cd C:\Users\RAMI\Projet_Fog\client_flutter
flutter run
```

---

## 🪟 Windows Batch Script (All-in-One)

Save as `start_all.bat` in project root:

```batch
@echo off
echo ========================================
echo Starting Fog Computing System
echo ========================================
echo.

echo Starting Server 1...
start "Fog Server 1" cmd /k "cd fog_server && python run_server1.py"
timeout /t 2 /nobreak >nul

echo Starting Fog Node 2...
start "Fog Node 2" cmd /k "cd fog_server && python run_fog2.py"
timeout /t 2 /nobreak >nul

echo Starting Fog Node 3...
start "Fog Node 3" cmd /k "cd fog_server && python run_fog3.py"
timeout /t 2 /nobreak >nul

echo Starting Fog Node 4...
start "Fog Node 4" cmd /k "cd fog_server && python run_fog4.py"
timeout /t 2 /nobreak >nul

echo Starting Admin Dashboard...
start "Admin Dashboard" cmd /k "cd fog_server && python run_dashboard.py"
timeout /t 2 /nobreak >nul

echo.
echo ========================================
echo All servers started!
echo ========================================
echo.
echo Fog Servers:
echo   - Server 1: http://localhost:5000
echo   - Fog Node 2: http://localhost:5001
echo   - Fog Node 3: http://localhost:5002
echo   - Fog Node 4: http://localhost:5003
echo.
echo Admin Dashboard: http://localhost:8080
echo.
echo To run Flutter app, open new terminal and run:
echo   cd client_flutter
echo   flutter run
echo.
pause
```

**Usage:**
```bash
# Double-click start_all.bat
# OR
start_all.bat
```

---

## 🐧 Linux/Mac Script (All-in-One)

Save as `start_all.sh` in project root:

```bash
#!/bin/bash

echo "========================================"
echo "Starting Fog Computing System"
echo "========================================"
echo ""

# Start all servers in background
cd fog_server

echo "Starting Server 1..."
python run_server1.py &
sleep 2

echo "Starting Fog Node 2..."
python run_fog2.py &
sleep 2

echo "Starting Fog Node 3..."
python run_fog3.py &
sleep 2

echo "Starting Fog Node 4..."
python run_fog4.py &
sleep 2

echo "Starting Admin Dashboard..."
python run_dashboard.py &
sleep 2

echo ""
echo "========================================"
echo "All servers started!"
echo "========================================"
echo ""
echo "Fog Servers:"
echo "  - Server 1: http://localhost:5000"
echo "  - Fog Node 2: http://localhost:5001"
echo "  - Fog Node 3: http://localhost:5002"
echo "  - Fog Node 4: http://localhost:5003"
echo ""
echo "Admin Dashboard: http://localhost:8080"
echo ""
echo "To stop all servers: pkill -f 'python run_.*\.py'"
echo ""
```

**Usage:**
```bash
chmod +x start_all.sh
./start_all.sh
```

---

## ✅ Verification Commands

### Check All Servers Running
```bash
# Check HTTP ports
curl http://localhost:5000/health
curl http://localhost:5001/health
curl http://localhost:5002/health
curl http://localhost:5003/health

# Check Dashboard
curl http://localhost:8080
```

### Check Processes (Windows)
```bash
tasklist | findstr python
```

### Check Processes (Linux/Mac)
```bash
ps aux | grep "python run_"
```

---

## 🛑 Stop All Servers

### Windows
```bash
# Stop all Python processes
taskkill /F /IM python.exe

# Or close each terminal window
```

### Linux/Mac
```bash
# Stop all fog servers
pkill -f "python run_.*\.py"

# Or stop individually
pkill -f "run_server1.py"
pkill -f "run_fog2.py"
pkill -f "run_fog3.py"
pkill -f "run_fog4.py"
pkill -f "run_dashboard.py"
```

---

## 🔧 Troubleshooting Commands

### If Port Already in Use
```bash
# Windows - Find process using port
netstat -ano | findstr :5000

# Kill process (replace PID)
taskkill /PID <PID> /F

# Linux/Mac - Find process
lsof -i :5000

# Kill process
kill -9 <PID>
```

### Clean Flutter Build
```bash
cd client_flutter
flutter clean
flutter pub get
flutter run
```

### Reinstall Python Dependencies
```bash
cd fog_server
pip install -r requirements.txt --force-reinstall
```

---

## 📋 Quick Reference

| Component | Port | Command | URL |
|-----------|------|---------|-----|
| Server 1 | 5000 | `python run_server1.py` | http://localhost:5000 |
| Fog Node 2 | 5001 | `python run_fog2.py` | http://localhost:5001 |
| Fog Node 3 | 5002 | `python run_fog3.py` | http://localhost:5002 |
| Fog Node 4 | 5003 | `python run_fog4.py` | http://localhost:5003 |
| Dashboard | 8080 | `python run_dashboard.py` | http://localhost:8080 |
| Flutter App | - | `flutter run` | On device/emulator |

---

## 🎯 Recommended Startup Order

1. **First:** Start all 4 fog servers (Terminals 1-4)
2. **Second:** Start admin dashboard (Terminal 5)
3. **Third:** Run Flutter app (Terminal 6)

**Wait 5-10 seconds between each step** to ensure servers are ready.

---

## 💡 Pro Tips

1. **Use the batch script** (`start_all.bat`) for quick startup
2. **Check dashboard first** to verify all servers are online
3. **Test with dashboard** before running Flutter app
4. **Keep terminals open** - closing them stops the servers
5. **Use different terminal colors** to distinguish servers

---

## 🎓 Complete Workflow

```bash
# 1. Setup (one time)
cd fog_server && pip install -r requirements.txt
cd ../client_flutter && flutter pub get

# 2. Start everything
# Use start_all.bat OR start manually in 5 terminals

# 3. Verify
# Open http://localhost:8080 (dashboard)
# Check all 4 nodes show "online"

# 4. Test
# Use dashboard to send test location
# Check synchronization

# 5. Run app
# flutter run in client_flutter directory
# Enter phone number
# Grant location permission
# See your location on map!
```

---

**That's it! You now have all commands to run the complete project!** 🚀

