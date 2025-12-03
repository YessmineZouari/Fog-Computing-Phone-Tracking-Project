"""
Launcher script for Server 1
"""
from config import get_config
from fog_node import FogNode
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


if __name__ == "__main__":
    config = get_config("server1")
    node = FogNode(
        node_id=config["node_id"],
        http_port=config["http_port"],
        tcp_port=config["tcp_port"],
        fog_nodes=config["fog_nodes"]
    )
    try:
        node.start()
    except KeyboardInterrupt:
        print("\nShutting down Server 1...")
        node.stop()
