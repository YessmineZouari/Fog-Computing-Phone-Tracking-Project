"""
Location Manager - Manages client location data storage and retrieval
"""
import threading
from datetime import datetime
from typing import Dict, List, Optional


class LocationManager:
    """Thread-safe location data manager"""

    def __init__(self):
        self._locations: Dict[str, dict] = {}
        self._lock = threading.Lock()

    def update_location(self, client_id: str, latitude: float, longitude: float,
                        timestamp: Optional[str] = None) -> None:
        """
        Update or add a client location

        Args:
            client_id: Unique identifier for the client
            latitude: GPS latitude
            longitude: GPS longitude
            timestamp: Optional timestamp (defaults to current time)
        """
        if timestamp is None:
            timestamp = datetime.utcnow().isoformat()

        location_data = {
            "id": client_id,
            "latitude": latitude,
            "longitude": longitude,
            "timestamp": timestamp
        }

        with self._lock:
            self._locations[client_id] = location_data

    def get_all_locations(self) -> List[dict]:
        """
        Get all stored locations

        Returns:
            List of all location dictionaries
        """
        with self._lock:
            return list(self._locations.values())

    def get_location(self, client_id: str) -> Optional[dict]:
        """
        Get location for a specific client

        Args:
            client_id: Client identifier

        Returns:
            Location dictionary or None if not found
        """
        with self._lock:
            return self._locations.get(client_id)

    def remove_location(self, client_id: str) -> bool:
        """
        Remove a client location

        Args:
            client_id: Client identifier

        Returns:
            True if removed, False if not found
        """
        with self._lock:
            if client_id in self._locations:
                del self._locations[client_id]
                return True
            return False

    def clear_all(self) -> None:
        """Clear all locations"""
        with self._lock:
            self._locations.clear()

    def get_count(self) -> int:
        """Get total number of stored locations"""
        with self._lock:
            return len(self._locations)
