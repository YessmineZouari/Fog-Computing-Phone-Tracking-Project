"""
Launcher script for Fog Node 2
"""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from fog_node import FogNode
from config import get_config

if __name__ == "__main__":
    config = get_config("fog2")
    node = FogNode(
        node_id=config["node_id"],
        http_port=config["http_port"],
        tcp_port=config["tcp_port"],
        fog_nodes=config["fog_nodes"]
    )
    try:
        node.start()
    except KeyboardInterrupt:
        print("\nShutting down Fog Node 2...")
        node.stop()

