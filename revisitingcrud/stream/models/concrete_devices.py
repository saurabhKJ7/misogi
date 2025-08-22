from typing import Dict
from .streaming_device import StreamingDevice
from .media_content import MediaContent


class SmartTV(StreamingDevice):
    def __init__(self, device_id: str, device_name: str, screen_size: str = "55inch"):
        super().__init__(device_id, device_name, "SmartTV")
        self.screen_size = screen_size
        self.supported_qualities = ["low", "standard", "hd", "4k"]
        self.surround_sound = True
        self.hdr_support = True
        self.network_speed = 100.0
    
    def connect(self) -> str:
        self.is_connected = True
        return f"SmartTV {self.device_name} connected successfully with {self.screen_size} screen"
    
    def stream_content(self, content: MediaContent) -> str:
        if not self.is_connected:
            return "SmartTV is not connected"
        
        compatibility = self.check_compatibility(content)
        if not compatibility["can_play"]:
            return f"Cannot play content: {compatibility.get('reason', 'Unknown error')}"
        
        play_message = content.play()
        quality_info = f" at {self.current_quality} quality on {self.screen_size} screen"
        if self.surround_sound:
            quality_info += " with surround sound"
        
        return play_message + quality_info
    
    def adjust_quality(self, quality: str) -> str:
        if quality in self.supported_qualities:
            self.current_quality = quality
            return f"SmartTV quality adjusted to {quality}"
        else:
            return f"Quality {quality} not supported. Available: {', '.join(self.supported_qualities)}"
    
    def get_device_info(self) -> Dict:
        info = super().get_device_info()
        info.update({
            "screen_size": self.screen_size,
            "surround_sound": self.surround_sound,
            "hdr_support": self.hdr_support
        })
        return info


class Laptop(StreamingDevice):
    def __init__(self, device_id: str, device_name: str, screen_size: str = "15inch"):
        super().__init__(device_id, device_name, "Laptop")
        self.screen_size = screen_size
        self.supported_qualities = ["low", "standard", "hd"]
        self.headphone_support = True
        self.battery_optimization = True
        self.network_speed = 75.0
    
    def connect(self) -> str:
        self.is_connected = True
        return f"Laptop {self.device_name} connected successfully with {self.screen_size} screen"
    
    def stream_content(self, content: MediaContent) -> str:
        if not self.is_connected:
            return "Laptop is not connected"
        
        compatibility = self.check_compatibility(content)
        if not compatibility["can_play"]:
            return f"Cannot play content: {compatibility.get('reason', 'Unknown error')}"
        
        play_message = content.play()
        quality_info = f" at {self.current_quality} quality on {self.screen_size} screen"
        if self.headphone_support:
            quality_info += " with headphone support"
        
        return play_message + quality_info
    
    def adjust_quality(self, quality: str) -> str:
        if quality in self.supported_qualities:
            self.current_quality = quality
            return f"Laptop quality adjusted to {quality}"
        else:
            return f"Quality {quality} not supported. Available: {', '.join(self.supported_qualities)}"
    
    def get_device_info(self) -> Dict:
        info = super().get_device_info()
        info.update({
            "screen_size": self.screen_size,
            "headphone_support": self.headphone_support,
            "battery_optimization": self.battery_optimization
        })
        return info


class Mobile(StreamingDevice):
    def __init__(self, device_id: str, device_name: str, screen_size: str = "6inch"):
        super().__init__(device_id, device_name, "Mobile")
        self.screen_size = screen_size
        self.supported_qualities = ["low", "standard", "hd"]
        self.battery_optimization = True
        self.data_saver_mode = False
        self.network_speed = 25.0
    
    def connect(self) -> str:
        self.is_connected = True
        return f"Mobile {self.device_name} connected successfully with {self.screen_size} screen"
    
    def stream_content(self, content: MediaContent) -> str:
        if not self.is_connected:
            return "Mobile is not connected"
        
        compatibility = self.check_compatibility(content)
        if not compatibility["can_play"]:
            return f"Cannot play content: {compatibility.get('reason', 'Unknown error')}"
        
        play_message = content.play()
        quality_info = f" at {self.current_quality} quality on {self.screen_size} screen"
        if self.data_saver_mode:
            quality_info += " with data saver mode"
        
        return play_message + quality_info
    
    def adjust_quality(self, quality: str) -> str:
        if quality in self.supported_qualities:
            self.current_quality = quality
            return f"Mobile quality adjusted to {quality}"
        else:
            return f"Quality {quality} not supported. Available: {', '.join(self.supported_qualities)}"
    
    def toggle_data_saver(self) -> str:
        self.data_saver_mode = not self.data_saver_mode
        if self.data_saver_mode:
            self.current_quality = "low"
        return f"Data saver mode {'enabled' if self.data_saver_mode else 'disabled'}"
    
    def get_device_info(self) -> Dict:
        info = super().get_device_info()
        info.update({
            "screen_size": self.screen_size,
            "battery_optimization": self.battery_optimization,
            "data_saver_mode": self.data_saver_mode
        })
        return info


class SmartSpeaker(StreamingDevice):
    def __init__(self, device_id: str, device_name: str, audio_quality: str = "high"):
        super().__init__(device_id, device_name, "SmartSpeaker")
        self.audio_quality = audio_quality
        self.supported_qualities = ["low", "standard", "high", "lossless"]
        self.voice_control = True
        self.surround_sound = False
        self.network_speed = 30.0
    
    def connect(self) -> str:
        self.is_connected = True
        return f"SmartSpeaker {self.device_name} connected successfully with {self.audio_quality} audio"
    
    def stream_content(self, content: MediaContent) -> str:
        if not self.is_connected:
            return "SmartSpeaker is not connected"
        
        # SmartSpeaker can only play audio content
        if hasattr(content, 'duration_minutes') and not hasattr(content, 'artist'):
            return f"Cannot play video content on SmartSpeaker. Content: {content.title}"
        
        compatibility = self.check_compatibility(content)
        if not compatibility["can_play"]:
            return f"Cannot play content: {compatibility.get('reason', 'Unknown error')}"
        
        play_message = content.play()
        quality_info = f" at {self.current_quality} audio quality"
        if self.voice_control:
            quality_info += " with voice control"
        
        return play_message + quality_info
    
    def adjust_quality(self, quality: str) -> str:
        if quality in self.supported_qualities:
            self.current_quality = quality
            return f"SmartSpeaker audio quality adjusted to {quality}"
        else:
            return f"Quality {quality} not supported. Available: {', '.join(self.supported_qualities)}"
    
    def voice_command(self, command: str) -> str:
        if not self.voice_control:
            return "Voice control not available"
        
        if "play" in command.lower():
            return "Voice command recognized: Play music"
        elif "pause" in command.lower():
            return "Voice command recognized: Pause music"
        elif "next" in command.lower():
            return "Voice command recognized: Next track"
        else:
            return f"Voice command not recognized: {command}"
    
    def get_device_info(self) -> Dict:
        info = super().get_device_info()
        info.update({
            "audio_quality": self.audio_quality,
            "voice_control": self.voice_control,
            "surround_sound": self.surround_sound
        })
        return info
