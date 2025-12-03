"""
Fog Node - Unified Flask server that acts as both entry point and fog node
"""
from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from typing import Dict, List
from location_manager import LocationManager
from tcp_handler import TCPHandler

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class FogNode:
    """Unified fog node server"""
    
    def __init__(self, node_id: str, http_port: int, tcp_port: int, fog_nodes: List[Dict]):
        """
        Initialize fog node
        
        Args:
            node_id: Unique identifier for this node
            http_port: Port for HTTP/Flask server
            tcp_port: Port for TCP fog-to-fog communication
            fog_nodes: List of other fog node configurations
        """
        self.node_id = node_id
        self.http_port = http_port
        self.tcp_port = tcp_port
        self.fog_nodes = fog_nodes
        
        # Activity log for monitoring
        self.activity_log = []
        self.max_log_entries = 100  # Keep last 100 entries
        self.log_retention_minutes = 5  # Keep entries for 5 minutes
        
        # Initialize Flask app
        self.app = Flask(__name__)
        CORS(self.app)  # Enable CORS for Flutter app
        
        # Initialize location manager
        self.location_manager = LocationManager()
        
        # Initialize TCP handler
        self.tcp_handler = TCPHandler(
            node_id=node_id,
            tcp_port=tcp_port,
            fog_nodes=fog_nodes,
            on_location_update=self._on_tcp_location_update
        )
        
        # Setup Flask routes
        self._setup_routes()
    
    def _add_activity(self, event_type: str, message: str, data: dict = None):
        """Add activity to log"""
        from datetime import datetime, timedelta
        entry = {
            "timestamp": datetime.now().isoformat(),
            "type": event_type,  # "http_received", "tcp_sent", "tcp_received", "location_updated"
            "message": message,
            "data": data or {}
        }
        self.activity_log.append(entry)
        
        # Automatic cleanup: Remove old entries (older than retention time)
        cutoff_time = datetime.now() - timedelta(minutes=self.log_retention_minutes)
        self.activity_log = [
            entry for entry in self.activity_log 
            if datetime.fromisoformat(entry["timestamp"]) > cutoff_time
        ]
        
        # Also limit by count (keep last N entries)
        if len(self.activity_log) > self.max_log_entries:
            self.activity_log = self.activity_log[-self.max_log_entries:]
        
        logger.info(f"[{self.node_id}] {message}")
    
    def _setup_routes(self) -> None:
        """Setup Flask HTTP routes"""
        
        @self.app.route('/position', methods=['POST'])
        def receive_position():
            """Receive location update from client"""
            try:
                data = request.get_json()
                
                if not data:
                    return jsonify({"error": "No JSON data provided"}), 400
                
                client_id = data.get('id')
                content = data.get('content', {})
                latitude = content.get('latitude')
                longitude = content.get('longitude')
                
                if not client_id:
                    return jsonify({"error": "Missing 'id' field"}), 400
                
                if latitude is None or longitude is None:
                    return jsonify({"error": "Missing latitude or longitude"}), 400
                
                # Log HTTP request received
                self._add_activity(
                    "http_received",
                    f"Received location from client {client_id}",
                    {
                        "client_id": client_id,
                        "latitude": latitude,
                        "longitude": longitude,
                        "source": "http_post"
                    }
                )
                
                # Update local database
                self.location_manager.update_location(client_id, latitude, longitude)
                
                # Broadcast to other fog nodes via TCP
                location = self.location_manager.get_location(client_id)
                if location:
                    self._add_activity(
                        "tcp_sent",
                        f"Broadcasting location to {len(self.fog_nodes)} fog nodes",
                        {
                            "client_id": client_id,
                            "target_nodes": [node['id'] for node in self.fog_nodes]
                        }
                    )
                    self.tcp_handler.broadcast_location(
                        client_id,
                        latitude,
                        longitude,
                        location['timestamp']
                    )
                
                logger.info(f"[{self.node_id}] Received location from client {client_id}: ({latitude}, {longitude})")
                
                # Return all locations to client
                all_locations = self.location_manager.get_all_locations()
                return jsonify(all_locations), 200
                
            except Exception as e:
                logger.error(f"[{self.node_id}] Error processing position: {e}")
                return jsonify({"error": str(e)}), 500
        
        @self.app.route('/positions', methods=['GET'])
        def get_all_positions():
            """Get all client positions"""
            try:
                all_locations = self.location_manager.get_all_locations()
                return jsonify(all_locations), 200
            except Exception as e:
                logger.error(f"[{self.node_id}] Error getting positions: {e}")
                return jsonify({"error": str(e)}), 500
        
        @self.app.route('/health', methods=['GET'])
        def health_check():
            """Health check endpoint"""
            return jsonify({
                "status": "healthy",
                "node_id": self.node_id,
                "location_count": self.location_manager.get_count()
            }), 200
        
        @self.app.route('/activity', methods=['GET'])
        def get_activity():
            """Get activity log for monitoring"""
            return jsonify({
                "node_id": self.node_id,
                "activities": self.activity_log[-50:]  # Last 50 entries
            }), 200
    
    def _on_tcp_location_update(self, client_id: str, latitude: float, 
                                longitude: float, timestamp: str) -> None:
        """
        Callback when location update is received from another fog node via TCP
        
        Args:
            client_id: Client identifier
            latitude: GPS latitude
            longitude: GPS longitude
            timestamp: Location timestamp
        """
        self.location_manager.update_location(client_id, latitude, longitude, timestamp)
        
        # Log TCP received
        self._add_activity(
            "tcp_received",
            f"Received location sync from fog network",
            {
                "client_id": client_id,
                "latitude": latitude,
                "longitude": longitude,
                "source": "tcp_sync"
            }
        )
        
        logger.info(f"[{self.node_id}] Synced location from fog network: {client_id}")
    
    def start(self) -> None:
        """Start the fog node server"""
        # Start TCP handler
        self.tcp_handler.start_server()
        
        # Start Flask server
        logger.info(f"[{self.node_id}] Starting HTTP server on port {self.http_port}")
        logger.info(f"[{self.node_id}] Fog nodes: {[node['id'] for node in self.fog_nodes]}")
        self.app.run(host='0.0.0.0', port=self.http_port, debug=False, threaded=True)
    
    def stop(self) -> None:
        """Stop the fog node server"""
        self.tcp_handler.stop_server()
        logger.info(f"[{self.node_id}] Server stopped")

