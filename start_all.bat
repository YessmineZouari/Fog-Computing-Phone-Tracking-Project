@echo off
echo ========================================
echo Starting Fog Computing System
echo ========================================
echo.

cd /d %~dp0

echo [1/5] Starting Server 1...
start "Fog Server 1" cmd /k "cd fog_server && python run_server1.py"
timeout /t 2 /nobreak >nul

echo [2/5] Starting Fog Node 2...
start "Fog Node 2" cmd /k "cd fog_server && python run_fog2.py"
timeout /t 2 /nobreak >nul

echo [3/5] Starting Fog Node 3...
start "Fog Node 3" cmd /k "cd fog_server && python run_fog3.py"
timeout /t 2 /nobreak >nul

echo [4/5] Starting Fog Node 4...
start "Fog Node 4" cmd /k "cd fog_server && python run_fog4.py"
timeout /t 2 /nobreak >nul

echo [5/5] Starting Admin Dashboard...
start "Admin Dashboard" cmd /k "cd fog_server && python run_dashboard.py"
timeout /t 3 /nobreak >nul

echo.
echo ========================================
echo All servers started!
echo ========================================
echo.
echo Fog Servers:
echo   - Server 1:     http://localhost:5000
echo   - Fog Node 2:    http://localhost:5001
echo   - Fog Node 3:    http://localhost:5002
echo   - Fog Node 4:    http://localhost:5003
echo.
echo Admin Dashboard:  http://localhost:8080
echo.
echo ========================================
echo To run Flutter app, open new terminal:
echo   cd client_flutter
echo   flutter run
echo ========================================
echo.
echo Press any key to open dashboard in browser...
pause >nul
start http://localhost:8080

