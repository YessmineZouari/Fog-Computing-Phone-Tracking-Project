#!/bin/bash

echo "Starting all Fog Computing servers..."
echo ""
echo "This will start 4 servers in the background."
echo "To stop all servers, run: pkill -f 'python run_.*\.py'"
echo ""

# Start servers in background
python run_server1.py &
sleep 1

python run_fog2.py &
sleep 1

python run_fog3.py &
sleep 1

python run_fog4.py &

echo ""
echo "All servers started!"
echo "Check logs above for server status."
echo ""
echo "To view running servers: ps aux | grep 'python run_'"
echo "To stop all servers: pkill -f 'python run_.*\.py'"

