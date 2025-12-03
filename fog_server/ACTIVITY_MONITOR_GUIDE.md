# Real-Time Activity Monitor Guide

## 🎯 What You'll See in the Dashboard

The dashboard now shows **real-time activity monitoring** that displays:

### 1. **Server Transitions** ✅
- When client randomly selects a different server
- Shows which server received the request
- Example: "📥 Server 1 - Received location from client 123456"

### 2. **HTTP Requests** 📥
- When any fog node receives location from client
- Shows client ID, coordinates, timestamp
- Color: Green

### 3. **TCP Broadcasting** 📤
- When a server broadcasts location to other fog nodes
- Shows which nodes are receiving the broadcast
- Example: "📤 Server 1 - Broadcasting to fog2, fog3, fog4"
- Color: Blue

### 4. **TCP Synchronization** 🔄
- When a fog node receives location from another node via TCP
- Shows the sync happening in real-time
- Example: "🔄 Fog Node 2 - Received location sync from fog network"
- Color: Orange

## 📊 Activity Monitor Features

### Real-Time Updates
- Auto-refreshes every 2 seconds
- Shows last 30 activities
- Sorted by timestamp (newest first)

### Activity Types

| Icon | Type | Description | Color |
|------|------|-------------|-------|
| 📥 | http_received | Client sent location to this node | Green |
| 📤 | tcp_sent | Node broadcasting to other nodes | Blue |
| 🔄 | tcp_received | Node received sync from other node | Orange |

### Information Displayed

Each activity shows:
- **Node Name**: Which fog node (Server 1, Fog Node 2, etc.)
- **Timestamp**: When it happened
- **Event Type**: http_received, tcp_sent, tcp_received
- **Details**: Client ID, coordinates, target nodes

## 🔍 Example Activity Flow

When a client sends location:

1. **📥 Server 1 - http_received**
   - "Received location from client 123456"
   - Client: 123456 | Lat: 37.4219983, Lng: -122.084

2. **📤 Server 1 - tcp_sent**
   - "Broadcasting location to 3 fog nodes"
   - → Nodes: fog2, fog3, fog4

3. **🔄 Fog Node 2 - tcp_received**
   - "Received location sync from fog network"
   - Client: 123456 | Lat: 37.4219983, Lng: -122.084

4. **🔄 Fog Node 3 - tcp_received**
   - "Received location sync from fog network"
   - Client: 123456 | Lat: 37.4219983, Lng: -122.084

5. **🔄 Fog Node 4 - tcp_received**
   - "Received location sync from fog network"
   - Client: 123456 | Lat: 37.4219983, Lng: -122.084

## 🎮 Dashboard Controls

### Auto-Refresh Toggle
- **ON** (Green): Updates every 2 seconds automatically
- **OFF** (Red): Manual refresh only
- Click button to toggle

### Clear Log
- Clears the activity display
- Doesn't clear server logs, just the dashboard view

## 📱 What You'll See When App Runs

### Example Activity Sequence:

```
📥 Server 1 - http_received (1:40:16 PM)
   Received location from client 123456
   Client: 123456 | Lat: 37.421998, Lng: -122.084

📤 Server 1 - tcp_sent (1:40:16 PM)
   Broadcasting location to 3 fog nodes
   → Nodes: fog2, fog3, fog4

🔄 Fog Node 2 - tcp_received (1:40:16 PM)
   Received location sync from fog network
   Client: 123456 | Lat: 37.421998, Lng: -122.084

🔄 Fog Node 3 - tcp_received (1:40:16 PM)
   Received location sync from fog network
   Client: 123456 | Lat: 37.421998, Lng: -122.084

🔄 Fog Node 4 - tcp_received (1:40:16 PM)
   Received location sync from fog network
   Client: 123456 | Lat: 37.421998, Lng: -122.084

📥 Fog Node 2 - http_received (1:40:26 PM)
   Received location from client 123456
   Client: 123456 | Lat: 37.421998, Lng: -122.084

📤 Fog Node 2 - tcp_sent (1:40:26 PM)
   Broadcasting location to 3 fog nodes
   → Nodes: server1, fog3, fog4
```

## ✅ This Shows:

1. **Random Server Selection**: Client switches between servers
2. **TCP Synchronization**: All nodes receive updates
3. **Real-Time Flow**: See data flow in real-time
4. **System Health**: Verify all nodes are communicating

## 🎯 How to Use

1. **Start all servers** (4 fog servers + dashboard)
2. **Open dashboard**: http://localhost:8080
3. **Run Flutter app** and send location
4. **Watch Activity Monitor** - see real-time activity!

The Activity Monitor shows everything that happens in your fog computing system!

