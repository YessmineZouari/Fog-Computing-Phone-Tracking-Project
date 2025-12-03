# Fog Computing Admin Dashboard

## 🎯 Overview

A web-based admin dashboard to monitor, test, and debug the fog computing system in real-time.

## ✨ Features

- **Real-time Node Monitoring**: See status of all 4 fog nodes
- **Location Tracking**: View all client locations across all nodes
- **Synchronization Check**: Verify all nodes have synchronized data
- **Test Interface**: Send test locations to any node
- **Auto-refresh**: Updates every 3 seconds
- **Visual Dashboard**: Beautiful, modern web interface

## 🚀 Quick Start

### Step 1: Start All Fog Servers

Make sure all 4 fog servers are running first:

```bash
# Terminal 1
python run_server1.py

# Terminal 2
python run_fog2.py

# Terminal 3
python run_fog3.py

# Terminal 4
python run_fog4.py
```

### Step 2: Start Admin Dashboard

```bash
cd fog_server
pip install -r requirements.txt  # If not already installed
python run_dashboard.py
```

### Step 3: Open Dashboard

Open your browser and go to:
```
http://localhost:8080
```

## 📊 Dashboard Features

### 1. Node Status Cards
- Shows online/offline status for each node
- Displays HTTP and TCP ports
- Shows number of locations stored
- Color-coded (green = online, red = offline)

### 2. Locations Panel
- Shows all client locations
- Displays which nodes have each location
- Shows coordinates and timestamps
- Updates in real-time

### 3. Test Panel
- **Send Test Location**: Send location to any specific node
- **Check Synchronization**: Verify all nodes have same data
- **Test Results**: See history of test operations
- **Clear Results**: Clear test history

## 🧪 Testing Features

### Send Test Location
1. Select target node (Server 1, Fog 2, 3, or 4)
2. Enter client ID
3. Enter latitude and longitude
4. Click "Send Test Location"
5. See result in test results panel

### Check Synchronization
1. Click "Check Synchronization"
2. See if all nodes have identical location data
3. Green = synchronized, Red = not synchronized

## 📡 API Endpoints

The dashboard provides these API endpoints:

- `GET /api/nodes/status` - Get status of all nodes
- `GET /api/locations` - Get all locations from all nodes
- `POST /api/test/send` - Send test location to a node
- `GET /api/test/sync-check` - Check if nodes are synchronized
- `GET /api/test/results` - Get test results history

## 🎨 Dashboard Interface

### Main Sections:
1. **Header**: Shows dashboard title and last update time
2. **Node Cards**: Status of each fog node
3. **Locations Panel**: All tracked locations
4. **Test Panel**: Testing interface
5. **Refresh Button**: Manual refresh (bottom right)

### Color Coding:
- 🟢 Green: Online/Success
- 🔴 Red: Offline/Error
- 🔵 Blue: Primary actions

## 🔧 Configuration

Dashboard connects to fog nodes on `localhost`:
- Server 1: Port 5000
- Fog Node 2: Port 5001
- Fog Node 3: Port 5002
- Fog Node 4: Port 5003

To change, edit `admin_dashboard.py`:
```python
BASE_URL = "http://localhost"  # Change if needed
```

## 📝 Usage Examples

### Example 1: Monitor All Nodes
1. Start dashboard
2. Watch node status cards
3. See real-time updates every 3 seconds

### Example 2: Test Location Sync
1. Click "Send Test Location"
2. Select "Fog Node 3"
3. Enter test data
4. Click "Check Synchronization"
5. Verify all nodes received the location

### Example 3: Debug Missing Location
1. Send location to Server 1
2. Check if it appears on all nodes
3. If not, check node status cards for offline nodes
4. Check test results for errors

## 🐛 Troubleshooting

### Dashboard won't start
- Check if port 8080 is available
- Make sure Flask is installed: `pip install -r requirements.txt`

### Can't see nodes
- Make sure all 4 fog servers are running
- Check node status cards show "offline"
- Verify fog servers are on correct ports

### Test location not syncing
- Check if target node is online
- Check other nodes are online
- Look at test results for error messages
- Use "Check Synchronization" to verify

### Dashboard shows old data
- Click refresh button (bottom right)
- Wait for auto-refresh (every 3 seconds)
- Check browser console for errors

## 🎯 Best Practices

1. **Always start fog servers first** before dashboard
2. **Use test panel** to verify system before Flutter app
3. **Check synchronization** after sending test locations
4. **Monitor node status** to catch offline nodes early
5. **Use test results** to debug issues

## 📱 Mobile Friendly

Dashboard is responsive and works on:
- Desktop browsers
- Tablets
- Mobile phones

## 🔐 Security Note

This dashboard is for **development/testing only**.
- No authentication
- Exposes all location data
- Should not be used in production without security

For production, add:
- Authentication
- HTTPS
- Rate limiting
- Access control

## 🎓 Learning

Use this dashboard to understand:
- How fog nodes communicate
- TCP synchronization in action
- Location data flow
- System health monitoring

Enjoy monitoring your fog computing system! 🌫️

