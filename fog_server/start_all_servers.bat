@echo off
echo Starting all Fog Computing servers...
echo.
echo This will open 4 command windows, one for each server.
echo Close all windows to stop the servers.
echo.

start "Fog Server 1" cmd /k "python run_server1.py"
timeout /t 2 /nobreak >nul

start "Fog Node 2" cmd /k "python run_fog2.py"
timeout /t 2 /nobreak >nul

start "Fog Node 3" cmd /k "python run_fog3.py"
timeout /t 2 /nobreak >nul

start "Fog Node 4" cmd /k "python run_fog4.py"

echo.
echo All servers started!
echo Check the 4 windows for server status.
pause

