"""
Quick test script to verify activity endpoint is working
"""
import requests
import json

def test_activity_endpoints():
    """Test activity endpoints on all fog nodes"""
    nodes = [
        {"id": "server1", "port": 5000},
        {"id": "fog2", "port": 5001},
        {"id": "fog3", "port": 5002},
        {"id": "fog4", "port": 5003},
    ]
    
    print("Testing Activity Endpoints...")
    print("=" * 50)
    
    for node in nodes:
        url = f"http://localhost:{node['port']}/activity"
        try:
            response = requests.get(url, timeout=2)
            if response.status_code == 200:
                data = response.json()
                activity_count = len(data.get("activities", []))
                print(f"✅ {node['id']} (port {node['port']}): {activity_count} activities")
            else:
                print(f"❌ {node['id']} (port {node['port']}): HTTP {response.status_code}")
        except requests.exceptions.ConnectionError:
            print(f"❌ {node['id']} (port {node['port']}): Server not running")
        except Exception as e:
            print(f"❌ {node['id']} (port {node['port']}): {str(e)}")
    
    print("\n" + "=" * 50)
    print("\nTesting Dashboard Activity API...")
    try:
        response = requests.get("http://localhost:8080/api/activity", timeout=2)
        if response.status_code == 200:
            data = response.json()
            total_activities = sum(len(node_data.get("activities", [])) for node_data in data.values())
            print(f"✅ Dashboard API: {total_activities} total activities from all nodes")
        else:
            print(f"❌ Dashboard API: HTTP {response.status_code}")
    except requests.exceptions.ConnectionError:
        print("❌ Dashboard API: Dashboard not running")
    except Exception as e:
        print(f"❌ Dashboard API: {str(e)}")

if __name__ == "__main__":
    test_activity_endpoints()

