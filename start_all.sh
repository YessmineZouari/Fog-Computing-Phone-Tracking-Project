#!/bin/bash

echo "========================================"
echo "Starting Fog Computing System"
echo "========================================"
echo ""

cd "$(dirname "$0")"

# Start all servers in background
cd fog_server

echo "[1/5] Starting Server 1..."
python run_server1.py > ../logs/server1.log 2>&1 &
SERVER1_PID=$!
sleep 2

echo "[2/5] Starting Fog Node 2..."
python run_fog2.py > ../logs/fog2.log 2>&1 &
FOG2_PID=$!
sleep 2

echo "[3/5] Starting Fog Node 3..."
python run_fog3.py > ../logs/fog3.log 2>&1 &
FOG3_PID=$!
sleep 2

echo "[4/5] Starting Fog Node 4..."
python run_fog4.py > ../logs/fog4.log 2>&1 &
FOG4_PID=$!
sleep 2

echo "[5/5] Starting Admin Dashboard..."
python run_dashboard.py > ../logs/dashboard.log 2>&1 &
DASHBOARD_PID=$!
sleep 2

# Save PIDs to file for easy stopping
echo $SERVER1_PID > ../logs/server1.pid
echo $FOG2_PID > ../logs/fog2.pid
echo $FOG3_PID > ../logs/fog3.pid
echo $FOG4_PID > ../logs/fog4.pid
echo $DASHBOARD_PID > ../logs/dashboard.pid

echo ""
echo "========================================"
echo "All servers started!"
echo "========================================"
echo ""
echo "Fog Servers:"
echo "  - Server 1:     http://localhost:5000"
echo "  - Fog Node 2:    http://localhost:5001"
echo "  - Fog Node 3:    http://localhost:5002"
echo "  - Fog Node 4:    http://localhost:5003"
echo ""
echo "Admin Dashboard:  http://localhost:8080"
echo ""
echo "========================================"
echo "To run Flutter app:"
echo "  cd client_flutter"
echo "  flutter run"
echo ""
echo "To stop all servers:"
echo "  ./stop_all.sh"
echo "  OR"
echo "  pkill -f 'python run_.*\.py'"
echo "========================================"
echo ""

# Try to open dashboard in browser
if command -v xdg-open &> /dev/null; then
    xdg-open http://localhost:8080
elif command -v open &> /dev/null; then
    open http://localhost:8080
fi

