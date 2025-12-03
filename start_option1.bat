@echo off
echo ========================================
echo Starting All Fog Servers (Option 1)
echo ========================================
echo.

echo Starting Server 1 (port 5000)...
start "Server 1" cmd /k "cd fog_server && python run_server1.py"

timeout /t 2 /nobreak >nul

echo Starting Fog Node 2 (port 5001)...
start "Fog Node 2" cmd /k "cd fog_server && python run_server2.py"

timeout /t 2 /nobreak >nul

echo Starting Fog Node 3 (port 5002)...
start "Fog Node 3" cmd /k "cd fog_server && python run_server3.py"

timeout /t 2 /nobreak >nul

echo Starting Fog Node 4 (port 5003)...
start "Fog Node 4" cmd /k "cd fog_server && python run_server4.py"

timeout /t 2 /nobreak >nul

echo Starting Dashboard (port 8080)...
start "Dashboard" cmd /k "cd fog_server && python run_dashboard.py"

echo.
echo ========================================
echo All servers started!
echo ========================================
echo.
echo Dashboard: http://localhost:8080
echo Your PC IP: 192.168.0.7
echo.
echo Press any key to exit...
pause >nul


