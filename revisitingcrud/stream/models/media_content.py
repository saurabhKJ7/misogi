from abc import ABC, abstractmethod
from typing import List, Optional
from dataclasses import dataclass
from datetime import timedelta
import math


@dataclass
class Rating:
    user_id: str
    rating: float
    timestamp: str


class MediaContent(ABC):
    def __init__(self, content_id: str, title: str, description: str, 
                 file_size_mb: float, is_premium: bool = False):
        self.content_id = content_id
        self.title = title
        self.description = description
        self.file_size_mb = file_size_mb
        self.is_premium = is_premium
        self.ratings: List[Rating] = []
        self.views = 0
        self.created_at = "2024-01-01"
    
    @abstractmethod
    def play(self) -> str:
        """Play the media content and return status message"""
        pass
    
    @abstractmethod
    def get_duration(self) -> timedelta:
        """Get the duration of the media content"""
        pass
    
    @abstractmethod
    def get_file_size(self) -> float:
        """Get the file size in MB"""
        pass
    
    @abstractmethod
    def calculate_streaming_cost(self, quality: str = "standard") -> float:
        """Calculate streaming cost based on quality and content type"""
        pass
    
    def add_rating(self, user_id: str, rating: float) -> None:
        """Add a rating from a user"""
        if 0.0 <= rating <= 5.0:
            new_rating = Rating(user_id=user_id, rating=rating, timestamp="2024-01-01")
            self.ratings.append(new_rating)
        else:
            raise ValueError("Rating must be between 0.0 and 5.0")
    
    def get_average_rating(self) -> float:
        """Get the average rating of the content"""
        if not self.ratings:
            return 0.0
        return sum(r.rating for r in self.ratings) / len(self.ratings)
    
    def is_premium_content(self) -> bool:
        """Check if the content is premium"""
        return self.is_premium
    
    def increment_views(self) -> None:
        """Increment view count"""
        self.views += 1
    
    def get_content_info(self) -> dict:
        """Get comprehensive content information"""
        return {
            "content_id": self.content_id,
            "title": self.title,
            "description": self.description,
            "file_size_mb": self.file_size_mb,
            "is_premium": self.is_premium,
            "average_rating": self.get_average_rating(),
            "total_ratings": len(self.ratings),
            "views": self.views,
            "created_at": self.created_at
        }
