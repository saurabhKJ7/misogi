from typing import List, Dict, Optional, Tuple
from datetime import datetime, timedelta
import random

from .media_content import MediaContent
from .concrete_media import Movie, TVShow, Podcast, Music
from .streaming_device import StreamingDevice
from .concrete_devices import SmartTV, Laptop, Mobile, SmartSpeaker
from .user import User, SubscriptionTier


class StreamingPlatform:
    def __init__(self, platform_name: str):
        self.platform_name = platform_name
        self.content_library: List[MediaContent] = []
        self.users: Dict[str, User] = {}
        self.devices: Dict[str, StreamingDevice] = {}
        self.streaming_sessions: Dict[str, Dict] = {}
        self.platform_analytics = {
            "total_users": 0,
            "total_content": 0,
            "total_streaming_hours": 0,
            "popular_content": [],
            "peak_hours": {},
            "subscription_distribution": {}
        }
    
    def add_content(self, content: MediaContent) -> str:
        """Add new content to the platform library"""
        if any(c.content_id == content.content_id for c in self.content_library):
            return f"Content with ID {content.content_id} already exists"
        
        self.content_library.append(content)
        self.platform_analytics["total_content"] = len(self.content_library)
        return f"Content '{content.title}' added successfully to {self.platform_name}"
    
    def remove_content(self, content_id: str) -> str:
        """Remove content from the platform library"""
        for i, content in enumerate(self.content_library):
            if content.content_id == content_id:
                removed_content = self.content_library.pop(i)
                self.platform_analytics["total_content"] = len(self.content_library)
                return f"Content '{removed_content.title}' removed successfully"
        return f"Content with ID {content_id} not found"
    
    def register_user(self, user: User) -> str:
        """Register a new user to the platform"""
        if user.user_id in self.users:
            return f"User with ID {user.user_id} already exists"
        
        self.users[user.user_id] = user
        self.platform_analytics["total_users"] = len(self.users)
        
        # Update subscription distribution
        tier = user.subscription_tier
        self.platform_analytics["subscription_distribution"][tier] = \
            self.platform_analytics["subscription_distribution"].get(tier, 0) + 1
        
        return f"User {user.username} registered successfully on {self.platform_name}"
    
    def register_device(self, device: StreamingDevice) -> str:
        """Register a new device to the platform"""
        if device.device_id in self.devices:
            return f"Device with ID {device.device_id} already exists"
        
        self.devices[device.device_id] = device
        return f"Device {device.device_name} registered successfully on {self.platform_name}"
    
    def start_streaming_session(self, user_id: str, content_id: str, device_id: str) -> str:
        """Start a new streaming session"""
        if user_id not in self.users:
            return "User not found"
        
        if content_id not in [c.content_id for c in self.content_library]:
            return "Content not found"
        
        if device_id not in self.devices:
            return "Device not found"
        
        user = self.users[user_id]
        content = next(c for c in self.content_library if c.content_id == content_id)
        device = self.devices[device_id]
        
        # Check if device is registered with user
        if device not in user.registered_devices:
            return "Device not registered with user"
        
        # Check content accessibility
        if not user._can_access_content(content):
            return f"Cannot access content '{content.title}' with current subscription or parental controls"
        
        # Check device compatibility
        compatibility = device.check_compatibility(content)
        if not compatibility["can_play"]:
            return f"Device {device.device_name} cannot play this content: {compatibility.get('reason', 'Unknown error')}"
        
        # Start streaming session
        session_id = f"{user_id}_{content_id}_{device_id}_{datetime.now().timestamp()}"
        self.streaming_sessions[session_id] = {
            "user_id": user_id,
            "content_id": content_id,
            "device_id": device_id,
            "start_time": datetime.now(),
            "status": "active",
            "quality": device.current_quality
        }
        
        # Connect device if not already connected
        if not device.is_connected:
            device.connect()
        
        return f"Streaming session started: {content.title} on {device.device_name}"
    
    def end_streaming_session(self, session_id: str, duration_minutes: int) -> str:
        """End a streaming session and record analytics"""
        if session_id not in self.streaming_sessions:
            return "Streaming session not found"
        
        session = self.streaming_sessions[session_id]
        session["status"] = "completed"
        session["end_time"] = datetime.now()
        session["duration_minutes"] = duration_minutes
        
        # Update user watch history and analytics
        user = self.users[session["user_id"]]
        content = next(c for c in self.content_library if c.content_id == session["content_id"])
        device = self.devices[session["device_id"]]
        
        watch_result = user.watch_content(content, device, duration_minutes)
        
        # Update platform analytics
        self.platform_analytics["total_streaming_hours"] += duration_minutes / 60
        
        # Update peak hours
        hour = session["start_time"].hour
        self.platform_analytics["peak_hours"][hour] = \
            self.platform_analytics["peak_hours"].get(hour, 0) + 1
        
        return f"Streaming session ended. {watch_result}"
    
    def get_content_recommendations(self, user_id: str, limit: int = 10) -> List[MediaContent]:
        """Get personalized content recommendations for a user"""
        if user_id not in self.users:
            return []
        
        user = self.users[user_id]
        return user.get_recommendations(self.content_library, limit)
    
    def search_content(self, query: str, content_type: str = None, genre: str = None) -> List[MediaContent]:
        """Search content by various criteria"""
        results = []
        query_lower = query.lower()
        
        for content in self.content_library:
            # Text search
            if (query_lower in content.title.lower() or 
                query_lower in content.description.lower()):
                results.append(content)
                continue
            
            # Type-specific search
            if content_type:
                if content_type.lower() == "movie" and isinstance(content, Movie):
                    results.append(content)
                elif content_type.lower() == "tvshow" and isinstance(content, TVShow):
                    results.append(content)
                elif content_type.lower() == "podcast" and isinstance(content, Podcast):
                    results.append(content)
                elif content_type.lower() == "music" and isinstance(content, Music):
                    results.append(content)
                continue
            
            # Genre search
            if genre and hasattr(content, 'genre'):
                if genre.lower() == content.genre.lower():
                    results.append(content)
        
        return results
    
    def get_popular_content(self, limit: int = 10) -> List[Tuple[MediaContent, int]]:
        """Get most popular content based on views and ratings"""
        content_scores = []
        
        for content in self.content_library:
            score = content.views * 2 + content.get_average_rating() * 10
            content_scores.append((content, score))
        
        content_scores.sort(key=lambda x: x[1], reverse=True)
        return content_scores[:limit]
    
    def get_platform_analytics(self) -> Dict:
        """Get comprehensive platform analytics"""
        # Update popular content
        popular_content = self.get_popular_content(5)
        self.platform_analytics["popular_content"] = [
            {"title": content.title, "score": score} 
            for content, score in popular_content
        ]
        
        # Calculate average streaming time per user
        if self.platform_analytics["total_users"] > 0:
            avg_streaming_hours = self.platform_analytics["total_streaming_hours"] / self.platform_analytics["total_users"]
            self.platform_analytics["avg_streaming_hours_per_user"] = avg_streaming_hours
        
        return self.platform_analytics
    
    def get_user_analytics(self, user_id: str) -> Dict:
        """Get analytics for a specific user"""
        if user_id not in self.users:
            return {"error": "User not found"}
        
        user = self.users[user_id]
        return user.get_watch_analytics()
    
    def get_device_analytics(self, device_id: str) -> Dict:
        """Get analytics for a specific device"""
        if device_id not in self.devices:
            return {"error": "Device not found"}
        
        device = self.devices[device_id]
        device_info = device.get_device_info()
        
        # Add streaming session analytics
        device_sessions = [
            session for session in self.streaming_sessions.values() 
            if session["device_id"] == device_id
        ]
        
        device_info["total_sessions"] = len(device_sessions)
        device_info["total_streaming_time"] = sum(
            session.get("duration_minutes", 0) for session in device_sessions
        )
        
        return device_info
    
    def optimize_streaming_quality(self, device_id: str) -> str:
        """Automatically optimize streaming quality for a device"""
        if device_id not in self.devices:
            return "Device not found"
        
        device = self.devices[device_id]
        optimal_quality = device.get_optimal_quality()
        
        if optimal_quality != device.current_quality:
            return device.adjust_quality(optimal_quality)
        else:
            return f"Device {device.device_name} already at optimal quality: {optimal_quality}"
    
    def get_content_statistics(self) -> Dict:
        """Get content library statistics"""
        stats = {
            "total_content": len(self.content_library),
            "by_type": {
                "movies": len([c for c in self.content_library if isinstance(c, Movie)]),
                "tv_shows": len([c for c in self.content_library if isinstance(c, TVShow)]),
                "podcasts": len([c for c in self.content_library if isinstance(c, Podcast)]),
                "music": len([c for c in self.content_library if isinstance(c, Music)])
            },
            "by_premium": {
                "premium": len([c for c in self.content_library if c.is_premium_content()]),
                "free": len([c for c in self.content_library if not c.is_premium_content()])
            },
            "total_file_size_gb": sum(c.file_size_mb for c in self.content_library) / 1024
        }
        
        return stats
