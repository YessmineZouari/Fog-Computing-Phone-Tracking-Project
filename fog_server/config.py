"""
Configuration for fog nodes
"""
import os

# Configuration for all nodes
# For single PC deployment, use localhost
# For distributed deployment, replace with actual IP addresses

NODES_CONFIG = {
    "server1": {
        "node_id": "server1",
        "http_port": 5000,
        "tcp_port": 6000,
        "fog_nodes": [
            {"id": "fog2", "host": "localhost", "http_port": 5001, "tcp_port": 6001},
            {"id": "fog3", "host": "localhost", "http_port": 5002, "tcp_port": 6002},
            {"id": "fog4", "host": "localhost", "http_port": 5003, "tcp_port": 6003}
        ]
    },
    "fog2": {
        "node_id": "fog2",
        "http_port": 5001,
        "tcp_port": 6001,
        "fog_nodes": [
            {"id": "server1", "host": "localhost", "http_port": 5000, "tcp_port": 6000},
            {"id": "fog3", "host": "localhost", "http_port": 5002, "tcp_port": 6002},
            {"id": "fog4", "host": "localhost", "http_port": 5003, "tcp_port": 6003}
        ]
    },
    "fog3": {
        "node_id": "fog3",
        "http_port": 5002,
        "tcp_port": 6002,
        "fog_nodes": [
            {"id": "server1", "host": "localhost", "http_port": 5000, "tcp_port": 6000},
            {"id": "fog2", "host": "localhost", "http_port": 5001, "tcp_port": 6001},
            {"id": "fog4", "host": "localhost", "http_port": 5003, "tcp_port": 6003}
        ]
    },
    "fog4": {
        "node_id": "fog4",
        "http_port": 5003,
        "tcp_port": 6003,
        "fog_nodes": [
            {"id": "server1", "host": "localhost", "http_port": 5000, "tcp_port": 6000},
            {"id": "fog2", "host": "localhost", "http_port": 5001, "tcp_port": 6001},
            {"id": "fog3", "host": "localhost", "http_port": 5002, "tcp_port": 6002}
        ]
    }
}

def get_config(node_name: str) -> dict:
    """
    Get configuration for a specific node
    
    Args:
        node_name: Name of the node (server1, fog2, fog3, fog4)
        
    Returns:
        Configuration dictionary
    """
    config = NODES_CONFIG.get(node_name)
    if not config:
        raise ValueError(f"Unknown node name: {node_name}")
    
    # Allow environment variable override for distributed deployment
    # Example: export FOG2_HOST=192.168.1.101
    node_id = config["node_id"]
    for fog_node in config["fog_nodes"]:
        env_key = f"{fog_node['id'].upper()}_HOST"
        host_override = os.getenv(env_key)
        if host_override:
            fog_node["host"] = host_override
            print(f"Using {env_key}={host_override} for {fog_node['id']}")
    
    return config

