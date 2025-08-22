from datetime import timedelta
from typing import List, Optional
from .media_content import MediaContent


class Movie(MediaContent):
    def __init__(self, content_id: str, title: str, description: str, 
                 file_size_mb: float, duration_minutes: int, resolution: str, 
                 genre: str, director: str, is_premium: bool = False):
        super().__init__(content_id, title, description, file_size_mb, is_premium)
        self.duration_minutes = duration_minutes
        self.resolution = resolution
        self.genre = genre
        self.director = director
    
    def play(self) -> str:
        self.increment_views()
        return f"Playing movie: {self.title} ({self.duration_minutes} minutes, {self.resolution})"
    
    def get_duration(self) -> timedelta:
        return timedelta(minutes=self.duration_minutes)
    
    def get_file_size(self) -> float:
        return self.file_size_mb
    
    def calculate_streaming_cost(self, quality: str = "standard") -> float:
        base_cost = 0.05
        quality_multiplier = {"low": 0.7, "standard": 1.0, "hd": 1.5, "4k": 2.0}
        duration_hours = self.duration_minutes / 60
        
        if self.is_premium:
            base_cost *= 1.5
        
        return base_cost * quality_multiplier.get(quality, 1.0) * duration_hours
    
    def get_movie_info(self) -> dict:
        info = self.get_content_info()
        info.update({
            "type": "Movie",
            "duration_minutes": self.duration_minutes,
            "resolution": self.resolution,
            "genre": self.genre,
            "director": self.director
        })
        return info


class TVShow(MediaContent):
    def __init__(self, content_id: str, title: str, description: str, 
                 file_size_mb: float, seasons: int, episodes_per_season: int,
                 episode_duration_minutes: int, genre: str, is_premium: bool = False):
        super().__init__(content_id, title, description, file_size_mb, is_premium)
        self.seasons = seasons
        self.episodes_per_season = episodes_per_season
        self.episode_duration_minutes = episode_duration_minutes
        self.genre = genre
        self.current_episode = 1
        self.current_season = 1
    
    def play(self) -> str:
        self.increment_views()
        return f"Playing TV Show: {self.title} S{self.current_season}E{self.current_episode} ({self.episode_duration_minutes} minutes)"
    
    def get_duration(self) -> timedelta:
        return timedelta(minutes=self.episode_duration_minutes)
    
    def get_file_size(self) -> float:
        return self.file_size_mb
    
    def calculate_streaming_cost(self, quality: str = "standard") -> float:
        base_cost = 0.03
        quality_multiplier = {"low": 0.7, "standard": 1.0, "hd": 1.5, "4k": 2.0}
        duration_hours = self.episode_duration_minutes / 60
        
        if self.is_premium:
            base_cost *= 1.3
        
        return base_cost * quality_multiplier.get(quality, 1.0) * duration_hours
    
    def next_episode(self) -> None:
        if self.current_episode < self.episodes_per_season:
            self.current_episode += 1
        elif self.current_season < self.seasons:
            self.current_season += 1
            self.current_episode = 1
    
    def get_tvshow_info(self) -> dict:
        info = self.get_content_info()
        info.update({
            "type": "TV Show",
            "seasons": self.seasons,
            "episodes_per_season": self.episodes_per_season,
            "episode_duration_minutes": self.episode_duration_minutes,
            "genre": self.genre,
            "current_season": self.current_season,
            "current_episode": self.current_episode
        })
        return info


class Podcast(MediaContent):
    def __init__(self, content_id: str, title: str, description: str, 
                 file_size_mb: float, episode_number: int, duration_minutes: int,
                 transcript_available: bool, host: str, is_premium: bool = False):
        super().__init__(content_id, title, description, file_size_mb, is_premium)
        self.episode_number = episode_number
        self.duration_minutes = duration_minutes
        self.transcript_available = transcript_available
        self.host = host
    
    def play(self) -> str:
        self.increment_views()
        transcript_status = "with transcript" if self.transcript_available else "without transcript"
        return f"Playing Podcast: {self.title} Episode {self.episode_number} ({self.duration_minutes} minutes, {transcript_status})"
    
    def get_duration(self) -> timedelta:
        return timedelta(minutes=self.duration_minutes)
    
    def get_file_size(self) -> float:
        return self.file_size_mb
    
    def calculate_streaming_cost(self, quality: str = "standard") -> float:
        base_cost = 0.01
        quality_multiplier = {"low": 0.8, "standard": 1.0, "high": 1.2}
        duration_hours = self.duration_minutes / 60
        
        if self.is_premium:
            base_cost *= 1.2
        
        return base_cost * quality_multiplier.get(quality, 1.0) * duration_hours
    
    def get_podcast_info(self) -> dict:
        info = self.get_content_info()
        info.update({
            "type": "Podcast",
            "episode_number": self.episode_number,
            "duration_minutes": self.duration_minutes,
            "transcript_available": self.transcript_available,
            "host": self.host
        })
        return info


class Music(MediaContent):
    def __init__(self, content_id: str, title: str, description: str, 
                 file_size_mb: float, artist: str, album: str, duration_minutes: int,
                 lyrics_available: bool, genre: str, is_premium: bool = False):
        super().__init__(content_id, title, description, file_size_mb, is_premium)
        self.artist = artist
        self.album = album
        self.duration_minutes = duration_minutes
        self.lyrics_available = lyrics_available
        self.genre = genre
    
    def play(self) -> str:
        self.increment_views()
        lyrics_status = "with lyrics" if self.lyrics_available else "without lyrics"
        return f"Playing Music: {self.title} by {self.artist} from {self.album} ({self.duration_minutes} minutes, {lyrics_status})"
    
    def get_duration(self) -> timedelta:
        return timedelta(minutes=self.duration_minutes)
    
    def get_file_size(self) -> float:
        return self.file_size_mb
    
    def calculate_streaming_cost(self, quality: str = "standard") -> float:
        base_cost = 0.005
        quality_multiplier = {"low": 0.8, "standard": 1.0, "high": 1.3, "lossless": 2.0}
        duration_hours = self.duration_minutes / 60
        
        if self.is_premium:
            base_cost *= 1.1
        
        return base_cost * quality_multiplier.get(quality, 1.0) * duration_hours
    
    def get_music_info(self) -> dict:
        info = self.get_content_info()
        info.update({
            "type": "Music",
            "artist": self.artist,
            "album": self.album,
            "duration_minutes": self.duration_minutes,
            "lyrics_available": self.lyrics_available,
            "genre": self.genre
        })
        return info
