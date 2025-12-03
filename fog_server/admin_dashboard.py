"""
Admin Dashboard for Fog Computing System
Web interface to monitor and test all fog nodes
"""
from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import requests
import json
from datetime import datetime
import threading
import time

app = Flask(__name__)
CORS(app)

# Configuration - all fog nodes
# For single PC: use "localhost" for all nodes
# For distributed: set "host" to each PC's IP address
FOG_NODES = [
    {"id": "server1", "name": "Server 1", "http_port": 5000, "tcp_port": 6000, "host": "localhost"},
    {"id": "fog2", "name": "Fog Node 2", "http_port": 5001, "tcp_port": 6001, "host": "localhost"},
    {"id": "fog3", "name": "Fog Node 3", "http_port": 5002, "tcp_port": 6002, "host": "localhost"},
    {"id": "fog4", "name": "Fog Node 4", "http_port": 5003, "tcp_port": 6003, "host": "localhost"},
]

# For distributed deployment, update hosts above, for example:
# {"id": "server1", "name": "Server 1", "http_port": 5000, "tcp_port": 6000, "host": "192.168.1.100"},
# {"id": "fog2", "name": "Fog Node 2", "http_port": 5001, "tcp_port": 6001, "host": "192.168.1.101"},
# etc.

class DashboardMonitor:
    """Monitor fog nodes status and activity"""
    
    def __init__(self):
        self.node_status = {}
        self.location_history = []
        self.test_results = []
        
    def check_node_health(self, node):
        """Check if a fog node is online"""
        try:
            host = node.get("host", "localhost")
            url = f"http://{host}:{node['http_port']}/health"
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                data = response.json()
                return {
                    "online": True,
                    "status": data.get("status", "unknown"),
                    "location_count": data.get("location_count", 0),
                    "node_id": data.get("node_id", node["id"])
                }
        except:
            pass
        return {"online": False, "status": "offline", "location_count": 0}
    
    def get_all_locations(self, node):
        """Get all locations from a fog node"""
        try:
            host = node.get("host", "localhost")
            url = f"http://{host}:{node['http_port']}/positions"
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                return response.json()
        except:
            pass
        return []
    
    def get_node_activity(self, node):
        """Get activity log from a fog node"""
        try:
            host = node.get("host", "localhost")
            url = f"http://{host}:{node['http_port']}/activity"
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                return response.json()
        except:
            pass
        return {"node_id": node["id"], "activities": []}
    
    def send_test_location(self, node_id, client_id, lat, lng):
        """Send test location to a specific node"""
        node = next((n for n in FOG_NODES if n["id"] == node_id), None)
        if not node:
            return {"success": False, "error": "Node not found"}
        
        try:
            host = node.get("host", "localhost")
            url = f"http://{host}:{node['http_port']}/position"
            payload = {
                "id": client_id,
                "content": {"latitude": lat, "longitude": lng}
            }
            response = requests.post(
                url,
                json=payload,
                headers={"Content-Type": "application/json"},
                timeout=5
            )
            
            if response.status_code == 200:
                locations = response.json()
                return {
                    "success": True,
                    "node": node_id,
                    "locations_received": len(locations),
                    "locations": locations
                }
            else:
                return {"success": False, "error": f"HTTP {response.status_code}"}
        except Exception as e:
            return {"success": False, "error": str(e)}

# Global monitor instance
monitor = DashboardMonitor()

@app.route('/')
def index():
    """Main dashboard page"""
    return render_template('dashboard.html')

@app.route('/api/nodes/status')
def get_nodes_status():
    """Get status of all fog nodes"""
    status = {}
    for node in FOG_NODES:
        status[node["id"]] = {
            "name": node["name"],
            "http_port": node["http_port"],
            "tcp_port": node["tcp_port"],
            **monitor.check_node_health(node)
        }
    return jsonify(status)

@app.route('/api/locations')
def get_all_locations():
    """Get all locations from all nodes"""
    all_locations = {}
    for node in FOG_NODES:
        locations = monitor.get_all_locations(node)
        all_locations[node["id"]] = {
            "node_name": node["name"],
            "locations": locations,
            "count": len(locations)
        }
    return jsonify(all_locations)

@app.route('/api/test/send', methods=['POST'])
def test_send_location():
    """Test endpoint to send location to a node"""
    data = request.json
    node_id = data.get("node_id", "server1")
    client_id = data.get("client_id", "test_client")
    lat = float(data.get("latitude", 34.728))
    lng = float(data.get("longitude", 10.715))
    
    result = monitor.send_test_location(node_id, client_id, lat, lng)
    
    # Store test result
    monitor.test_results.append({
        "timestamp": datetime.now().isoformat(),
        "node": node_id,
        "client_id": client_id,
        "result": result
    })
    
    return jsonify(result)

@app.route('/api/test/results')
def get_test_results():
    """Get test results history"""
    return jsonify(monitor.test_results[-20:])  # Last 20 tests

@app.route('/api/activity')
def get_all_activity():
    """Get activity logs from all nodes"""
    all_activities = {}
    for node in FOG_NODES:
        activity = monitor.get_node_activity(node)
        all_activities[node["id"]] = activity
    return jsonify(all_activities)

@app.route('/api/test/sync-check')
def test_sync_check():
    """Test if all nodes have synchronized data"""
    all_locations = {}
    location_sets = {}
    
    for node in FOG_NODES:
        locations = monitor.get_all_locations(node)
        # Convert to set of (id, lat, lng) tuples for comparison
        location_set = set()
        location_list = []
        for loc in locations:
            loc_id = loc.get("id", "")
            lat = loc.get("latitude", 0)
            lng = loc.get("longitude", 0)
            location_tuple = (loc_id, round(lat, 6), round(lng, 6))
            location_set.add(location_tuple)
            location_list.append({
                "id": loc_id,
                "latitude": round(lat, 6),
                "longitude": round(lng, 6)
            })
        
        location_sets[node["id"]] = location_set
        all_locations[node["id"]] = {
            "node_name": node["name"],
            "locations": location_list,  # Use list for JSON serialization
            "count": len(location_set)
        }
    
    # Check if all nodes have same locations
    all_synced = True
    if len(location_sets) > 0:
        first_node_set = list(location_sets.values())[0]
        all_synced = all(
            location_sets[node_id] == first_node_set
            for node_id in location_sets.keys()
        )
    
    return jsonify({
        "synchronized": all_synced,
        "nodes": all_locations,
        "timestamp": datetime.now().isoformat()
    })

if __name__ == '__main__':
    print("=" * 60)
    print("Fog Computing Admin Dashboard")
    print("=" * 60)
    print("Access dashboard at: http://localhost:8080")
    print("=" * 60)
    app.run(host='0.0.0.0', port=8080, debug=True)

