"""
TCP Handler - Manages TCP communication between fog nodes
"""
import socket
import json
import threading
import logging
from typing import List, Dict, Callable, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TCPHandler:
    """Handles TCP communication for fog-to-fog node synchronization"""
    
    def __init__(self, node_id: str, tcp_port: int, fog_nodes: List[Dict], 
                 on_location_update: Callable):
        """
        Initialize TCP handler
        
        Args:
            node_id: Identifier for this node
            tcp_port: Port to listen for TCP connections
            fog_nodes: List of other fog node configurations
            on_location_update: Callback function when location update is received
        """
        self.node_id = node_id
        self.tcp_port = tcp_port
        self.fog_nodes = fog_nodes
        self.on_location_update = on_location_update
        self.running = False
        self.server_socket: Optional[socket.socket] = None
        self.server_thread: Optional[threading.Thread] = None
    
    def start_server(self) -> None:
        """Start TCP server to listen for incoming connections"""
        self.running = True
        self.server_thread = threading.Thread(target=self._run_server, daemon=True)
        self.server_thread.start()
        logger.info(f"[{self.node_id}] TCP server started on port {self.tcp_port}")
    
    def stop_server(self) -> None:
        """Stop TCP server"""
        self.running = False
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        logger.info(f"[{self.node_id}] TCP server stopped")
    
    def _run_server(self) -> None:
        """Run TCP server in background thread"""
        try:
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server_socket.bind(('0.0.0.0', self.tcp_port))
            self.server_socket.listen(5)
            self.server_socket.settimeout(1.0)  # Allow periodic checking of self.running
            
            while self.running:
                try:
                    client_socket, address = self.server_socket.accept()
                    client_thread = threading.Thread(
                        target=self._handle_client,
                        args=(client_socket, address),
                        daemon=True
                    )
                    client_thread.start()
                except socket.timeout:
                    continue
                except Exception as e:
                    if self.running:
                        logger.error(f"[{self.node_id}] Error accepting connection: {e}")
        except Exception as e:
            logger.error(f"[{self.node_id}] TCP server error: {e}")
    
    def _handle_client(self, client_socket: socket.socket, address: tuple) -> None:
        """Handle incoming TCP client connection"""
        try:
            data = b''
            while True:
                chunk = client_socket.recv(4096)
                if not chunk:
                    break
                data += chunk
                # Check if we have a complete JSON message (ends with })
                if b'}' in data:
                    break
            
            if data:
                message = json.loads(data.decode('utf-8'))
                self._process_message(message, address)
        except json.JSONDecodeError as e:
            logger.error(f"[{self.node_id}] Invalid JSON from {address}: {e}")
        except Exception as e:
            logger.error(f"[{self.node_id}] Error handling client {address}: {e}")
        finally:
            try:
                client_socket.close()
            except:
                pass
    
    def _process_message(self, message: dict, address: tuple) -> None:
        """Process received TCP message"""
        msg_type = message.get('type')
        source = message.get('source')
        
        # Ignore messages from ourselves
        if source == self.node_id:
            return
        
        if msg_type == 'location_update':
            data = message.get('data', {})
            client_id = data.get('id')
            latitude = data.get('latitude')
            longitude = data.get('longitude')
            timestamp = data.get('timestamp')
            
            if client_id and latitude is not None and longitude is not None:
                logger.info(f"[{self.node_id}] Received location update from {source}: {client_id}")
                self.on_location_update(client_id, latitude, longitude, timestamp)
        else:
            logger.warning(f"[{self.node_id}] Unknown message type: {msg_type}")
    
    def broadcast_location(self, client_id: str, latitude: float, longitude: float, 
                          timestamp: str) -> None:
        """
        Broadcast location update to all other fog nodes
        
        Args:
            client_id: Client identifier
            latitude: GPS latitude
            longitude: GPS longitude
            timestamp: Location timestamp
        """
        message = {
            "type": "location_update",
            "source": self.node_id,
            "data": {
                "id": client_id,
                "latitude": latitude,
                "longitude": longitude,
                "timestamp": timestamp
            }
        }
        
        message_json = json.dumps(message)
        message_bytes = message_json.encode('utf-8')
        
        for fog_node in self.fog_nodes:
            threading.Thread(
                target=self._send_to_node,
                args=(fog_node, message_bytes),
                daemon=True
            ).start()
    
    def _send_to_node(self, fog_node: dict, message_bytes: bytes) -> None:
        """Send message to a specific fog node"""
        host = fog_node.get('host', 'localhost')
        tcp_port = fog_node.get('tcp_port')
        
        if not tcp_port:
            logger.warning(f"[{self.node_id}] No TCP port for node {fog_node.get('id')}")
            return
        
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2.0)
            sock.connect((host, tcp_port))
            sock.sendall(message_bytes)
            sock.close()
            logger.debug(f"[{self.node_id}] Sent update to {fog_node.get('id')} at {host}:{tcp_port}")
        except ConnectionRefusedError:
            logger.warning(f"[{self.node_id}] Connection refused to {fog_node.get('id')} at {host}:{tcp_port}")
        except Exception as e:
            logger.error(f"[{self.node_id}] Error sending to {fog_node.get('id')}: {e}")

