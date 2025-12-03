"""
Launcher script for Admin Dashboard
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from admin_dashboard import app

if __name__ == "__main__":
    print("\n" + "=" * 60)
    print("🌫️  Fog Computing Admin Dashboard")
    print("=" * 60)
    print("📊 Dashboard URL: http://localhost:8080")
    print("🔍 Make sure all 4 fog servers are running first!")
    print("=" * 60 + "\n")
    
    try:
        app.run(host='0.0.0.0', port=8080, debug=True)
    except KeyboardInterrupt:
        print("\n\nDashboard stopped.")

