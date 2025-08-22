from typing import List, Dict, Set, Optional
from datetime import datetime, timedelta
from .media_content import MediaContent
from .streaming_device import StreamingDevice


class SubscriptionTier:
    FREE = "Free"
    PREMIUM = "Premium"
    FAMILY = "Family"


class User:
    def __init__(self, user_id: str, username: str, email: str, subscription_tier: str = SubscriptionTier.FREE):
        self.user_id = user_id
        self.username = username
        self.email = email
        self.subscription_tier = subscription_tier
        self.registration_date = datetime.now()
        self.last_login = datetime.now()
        
        # Content preferences and history
        self.watch_history: List[Dict] = []
        self.favorite_genres: Set[str] = set()
        self.favorite_artists: Set[str] = set()
        self.favorite_directors: Set[str] = set()
        self.ratings_given: Dict[str, float] = {}
        
        # Device management
        self.registered_devices: List[StreamingDevice] = []
        self.max_devices = self._get_max_devices()
        
        # Parental controls
        self.parental_controls_enabled = False
        self.max_content_rating = "PG-13"
        self.restricted_genres: Set[str] = set()
        
        # Analytics
        self.total_watch_time = timedelta()
        self.monthly_watch_time = timedelta()
        self.last_month_reset = datetime.now().month
    
    def _get_max_devices(self) -> int:
        """Get maximum allowed devices based on subscription tier"""
        device_limits = {
            SubscriptionTier.FREE: 1,
            SubscriptionTier.PREMIUM: 3,
            SubscriptionTier.FAMILY: 6
        }
        return device_limits.get(self.subscription_tier, 1)
    
    def upgrade_subscription(self, new_tier: str) -> str:
        """Upgrade user subscription tier"""
        if new_tier not in [SubscriptionTier.FREE, SubscriptionTier.PREMIUM, SubscriptionTier.FAMILY]:
            return "Invalid subscription tier"
        
        old_tier = self.subscription_tier
        self.subscription_tier = new_tier
        self.max_devices = self._get_max_devices()
        
        return f"Subscription upgraded from {old_tier} to {new_tier}. Max devices: {self.max_devices}"
    
    def register_device(self, device: StreamingDevice) -> str:
        """Register a new device for the user"""
        if len(self.registered_devices) >= self.max_devices:
            return f"Cannot register device. Maximum devices ({self.max_devices}) reached for {self.subscription_tier} tier"
        
        if device in self.registered_devices:
            return "Device already registered"
        
        self.registered_devices.append(device)
        return f"Device {device.device_name} registered successfully"
    
    def unregister_device(self, device_id: str) -> str:
        """Unregister a device"""
        for device in self.registered_devices:
            if device.device_id == device_id:
                self.registered_devices.remove(device)
                return f"Device {device.device_name} unregistered successfully"
        return "Device not found"
    
    def watch_content(self, content: MediaContent, device: StreamingDevice, duration_minutes: int) -> str:
        """Record content watching activity"""
        if not self._can_access_content(content):
            return f"Cannot watch {content.title}. Content not accessible with current subscription or parental controls."
        
        # Record watch history
        watch_record = {
            "content_id": content.content_id,
            "title": content.title,
            "device_id": device.device_id,
            "device_name": device.device_name,
            "duration_minutes": duration_minutes,
            "timestamp": datetime.now(),
            "quality": device.current_quality
        }
        
        self.watch_history.append(watch_record)
        
        # Update watch time analytics
        watch_duration = timedelta(minutes=duration_minutes)
        self.total_watch_time += watch_duration
        self.monthly_watch_time += watch_duration
        
        # Reset monthly watch time if month changed
        current_month = datetime.now().month
        if current_month != self.last_month_reset:
            self.monthly_watch_time = watch_duration
            self.last_month_reset = current_month
        
        # Update preferences based on content
        self._update_preferences(content)
        
        return f"Watched {content.title} for {duration_minutes} minutes on {device.device_name}"
    
    def _can_access_content(self, content: MediaContent) -> bool:
        """Check if user can access content based on subscription and parental controls"""
        # Check subscription tier for premium content
        if content.is_premium_content() and self.subscription_tier == SubscriptionTier.FREE:
            return False
        
        # Check parental controls
        if self.parental_controls_enabled:
            # This is a simplified check - in real implementation, content would have rating
            if hasattr(content, 'genre') and content.genre in self.restricted_genres:
                return False
        
        return True
    
    def _update_preferences(self, content: MediaContent) -> None:
        """Update user preferences based on watched content"""
        if hasattr(content, 'genre'):
            self.favorite_genres.add(content.genre)
        
        if hasattr(content, 'artist'):
            self.favorite_artists.add(content.artist)
        
        if hasattr(content, 'director'):
            self.favorite_directors.add(content.director)
    
    def rate_content(self, content_id: str, rating: float) -> str:
        """Rate content and update preferences"""
        if not (0.0 <= rating <= 5.0):
            return "Rating must be between 0.0 and 5.0"
        
        self.ratings_given[content_id] = rating
        return f"Rated content {content_id} with {rating} stars"
    
    def get_recommendations(self, content_library: List[MediaContent], limit: int = 10) -> List[MediaContent]:
        """Get content recommendations based on user preferences"""
        recommendations = []
        
        for content in content_library:
            if content.content_id in [w["content_id"] for w in self.watch_history]:
                continue  # Skip already watched content
            
            score = 0
            
            # Score based on genre preference
            if hasattr(content, 'genre') and content.genre in self.favorite_genres:
                score += 3
            
            # Score based on artist preference
            if hasattr(content, 'artist') and content.artist in self.favorite_artists:
                score += 2
            
            # Score based on director preference
            if hasattr(content, 'director') and content.director in self.favorite_directors:
                score += 2
            
            # Score based on content rating
            if content.get_average_rating() >= 4.0:
                score += 1
            
            if score > 0:
                recommendations.append((content, score))
        
        # Sort by score and return top recommendations
        recommendations.sort(key=lambda x: x[1], reverse=True)
        return [content for content, score in recommendations[:limit]]
    
    def enable_parental_controls(self, max_rating: str = "PG-13", restricted_genres: List[str] = None) -> str:
        """Enable parental controls for the user"""
        self.parental_controls_enabled = True
        self.max_content_rating = max_rating
        
        if restricted_genres:
            self.restricted_genres.update(restricted_genres)
        
        return f"Parental controls enabled. Max rating: {max_rating}, Restricted genres: {', '.join(self.restricted_genres)}"
    
    def disable_parental_controls(self) -> str:
        """Disable parental controls"""
        self.parental_controls_enabled = False
        return "Parental controls disabled"
    
    def get_watch_analytics(self) -> Dict:
        """Get comprehensive watch analytics"""
        return {
            "total_watch_time_hours": self.total_watch_time.total_seconds() / 3600,
            "monthly_watch_time_hours": self.monthly_watch_time.total_seconds() / 3600,
            "total_content_watched": len(self.watch_history),
            "favorite_genres": list(self.favorite_genres),
            "favorite_artists": list(self.favorite_artists),
            "favorite_directors": list(self.favorite_directors),
            "subscription_tier": self.subscription_tier,
            "registered_devices": len(self.registered_devices),
            "max_devices": self.max_devices,
            "parental_controls_enabled": self.parental_controls_enabled
        }
    
    def get_user_info(self) -> Dict:
        """Get comprehensive user information"""
        return {
            "user_id": self.user_id,
            "username": self.username,
            "email": self.email,
            "subscription_tier": self.subscription_tier,
            "registration_date": self.registration_date.strftime("%Y-%m-%d"),
            "last_login": self.last_login.strftime("%Y-%m-%d %H:%M:%S"),
            "registered_devices": [device.get_device_info() for device in self.registered_devices],
            "watch_analytics": self.get_watch_analytics()
        }
