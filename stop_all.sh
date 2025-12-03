#!/bin/bash

echo "Stopping all Fog Computing servers..."

# Kill by PID files if they exist
if [ -d "logs" ]; then
    for pidfile in logs/*.pid; do
        if [ -f "$pidfile" ]; then
            PID=$(cat "$pidfile")
            if ps -p $PID > /dev/null 2>&1; then
                kill $PID 2>/dev/null
                echo "Stopped process $PID"
            fi
        fi
    done
fi

# Kill by process name as fallback
pkill -f "run_server1.py" 2>/dev/null
pkill -f "run_fog2.py" 2>/dev/null
pkill -f "run_fog3.py" 2>/dev/null
pkill -f "run_fog4.py" 2>/dev/null
pkill -f "run_dashboard.py" 2>/dev/null

echo "All servers stopped!"

