from abc import ABC, abstractmethod
from typing import Dict, List, Optional
from .media_content import MediaContent


class StreamingDevice(ABC):
    def __init__(self, device_id: str, device_name: str, device_type: str):
        self.device_id = device_id
        self.device_name = device_name
        self.device_type = device_type
        self.is_connected = False
        self.current_quality = "standard"
        self.supported_qualities = ["low", "standard"]
        self.battery_level = 100
        self.network_speed = 50.0
    
    @abstractmethod
    def connect(self) -> str:
        """Connect the device to the streaming platform"""
        pass
    
    @abstractmethod
    def stream_content(self, content: MediaContent) -> str:
        """Stream media content on the device"""
        pass
    
    @abstractmethod
    def adjust_quality(self, quality: str) -> str:
        """Adjust streaming quality based on device capabilities"""
        pass
    
    def get_device_info(self) -> Dict:
        """Get comprehensive device information"""
        return {
            "device_id": self.device_id,
            "device_name": self.device_name,
            "device_type": self.device_type,
            "is_connected": self.is_connected,
            "current_quality": self.current_quality,
            "supported_qualities": self.supported_qualities,
            "battery_level": self.battery_level,
            "network_speed": self.network_speed
        }
    
    def check_compatibility(self, content: MediaContent) -> Dict:
        """Check if content is compatible with the device"""
        compatibility = {
            "can_play": True,
            "optimal_quality": self.current_quality,
            "battery_impact": "low",
            "network_requirements": "standard"
        }
        
        if content.is_premium_content():
            if "hd" not in self.supported_qualities:
                compatibility["can_play"] = False
                compatibility["reason"] = "Premium content requires HD quality support"
        
        return compatibility
    
    def disconnect(self) -> str:
        """Disconnect the device from the streaming platform"""
        if self.is_connected:
            self.is_connected = False
            return f"{self.device_name} disconnected successfully"
        return f"{self.device_name} is already disconnected"
    
    def update_network_speed(self, speed: float) -> None:
        """Update network speed for quality optimization"""
        self.network_speed = speed
        if speed < 10.0 and "low" in self.supported_qualities:
            self.adjust_quality("low")
        elif speed > 100.0 and "hd" in self.supported_qualities:
            self.adjust_quality("hd")
    
    def get_optimal_quality(self) -> str:
        """Get optimal quality based on device capabilities and network"""
        if self.network_speed < 10.0:
            return "low"
        elif self.network_speed > 100.0 and "4k" in self.supported_qualities:
            return "4k"
        elif self.network_speed > 50.0 and "hd" in self.supported_qualities:
            return "hd"
        else:
            return "standard"
