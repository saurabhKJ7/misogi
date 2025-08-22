#!/usr/bin/env python3
"""
Media Streaming Platform Demo
Demonstrates the comprehensive media streaming platform with abstraction and polymorphism.
"""

from models import (
    Movie, TVShow, Podcast, Music,
    SmartTV, Laptop, Mobile, SmartSpeaker,
    User, SubscriptionTier, StreamingPlatform
)


def create_sample_content():
    """Create sample media content for demonstration"""
    print("Creating sample media content...")
    
    # Movies
    movies = [
        Movie("M001", "The Matrix", "A computer hacker learns about the true nature of reality", 
              2048.0, 136, "4K", "Sci-Fi", "Lana Wachowski", True),
        Movie("M002", "Inception", "A thief who steals corporate secrets through dream-sharing technology", 
              3072.0, 148, "4K", "Sci-Fi", "Christopher Nolan", True),
        Movie("M003", "The Shawshank Redemption", "Two imprisoned men bond over a number of years", 
              1536.0, 142, "HD", "Drama", "Frank Darabont", False)
    ]
    
    # TV Shows
    tv_shows = [
        TVShow("TV001", "Breaking Bad", "A high school chemistry teacher turned methamphetamine manufacturer", 
               512.0, 5, 13, 47, "Crime", True),
        TVShow("TV002", "Friends", "Follows the personal and professional lives of six friends", 
               256.0, 10, 24, 22, "Comedy", False)
    ]
    
    # Podcasts
    podcasts = [
        Podcast("P001", "The Daily", "The biggest stories of our time, told by the best journalists", 
                128.0, 1, 30, True, "The New York Times", False),
        Podcast("P002", "Serial", "Investigative journalism podcast", 
                256.0, 1, 45, True, "Sarah Koenig", True)
    ]
    
    # Music
    music = [
        Music("MU001", "Bohemian Rhapsody", "Epic rock song with multiple sections", 
              32.0, "Queen", "A Night at the Opera", 5.9, True, "Rock", False),
        Music("MU002", "Hotel California", "Classic rock ballad", 
              28.0, "Eagles", "Hotel California", 6.3, True, "Rock", False),
        Music("MU003", "Imagine", "Peaceful piano ballad", 
              24.0, "John Lennon", "Imagine", 3.3, True, "Pop", False)
    ]
    
    all_content = movies + tv_shows + podcasts + music
    print(f"Created {len(all_content)} content items")
    return all_content


def create_sample_devices():
    """Create sample streaming devices for demonstration"""
    print("Creating sample streaming devices...")
    
    devices = [
        SmartTV("D001", "Living Room TV", "65inch"),
        SmartTV("D002", "Bedroom TV", "55inch"),
        Laptop("D003", "Work Laptop", "15inch"),
        Laptop("D004", "Personal Laptop", "13inch"),
        Mobile("D005", "iPhone 15", "6inch"),
        Mobile("D006", "Samsung Galaxy", "6.7inch"),
        SmartSpeaker("D007", "Kitchen Speaker", "high"),
        SmartSpeaker("D008", "Bedroom Speaker", "lossless")
    ]
    
    print(f"Created {len(devices)} devices")
    return devices


def create_sample_users():
    """Create sample users for demonstration"""
    print("Creating sample users...")
    
    users = [
        User("U001", "john_doe", "john@example.com", SubscriptionTier.PREMIUM),
        User("U002", "jane_smith", "jane@example.com", SubscriptionTier.FAMILY),
        User("U003", "bob_wilson", "bob@example.com", SubscriptionTier.FREE)
    ]
    
    print(f"Created {len(users)} users")
    return users


def demonstrate_content_features(content_library):
    """Demonstrate media content features"""
    print("\n" + "="*60)
    print("DEMONSTRATING MEDIA CONTENT FEATURES")
    print("="*60)
    
    for content in content_library:
        print(f"\nContent: {content.title}")
        print(f"Type: {content.__class__.__name__}")
        print(f"Duration: {content.get_duration()}")
        print(f"File Size: {content.get_file_size()} MB")
        print(f"Premium: {content.is_premium_content()}")
        print(f"Average Rating: {content.get_average_rating():.1f}")
        
        # Demonstrate polymorphic play method
        print(f"Play: {content.play()}")
        
        # Demonstrate streaming cost calculation
        for quality in ["low", "standard", "hd"]:
            if quality in ["hd", "4k"] and not hasattr(content, 'resolution'):
                continue
            cost = content.calculate_streaming_cost(quality)
            print(f"Streaming cost ({quality}): ${cost:.4f}")
        
        # Add some ratings
        content.add_rating("user1", 4.5)
        content.add_rating("user2", 4.0)
        print(f"After ratings - Average: {content.get_average_rating():.1f}")


def demonstrate_device_features(devices, content_library):
    """Demonstrate streaming device features"""
    print("\n" + "="*60)
    print("DEMONSTRATING STREAMING DEVICE FEATURES")
    print("="*60)
    
    for device in devices:
        print(f"\nDevice: {device.device_name} ({device.device_type})")
        
        # Connect device
        print(f"Connect: {device.connect()}")
        
        # Show device info
        device_info = device.get_device_info()
        print(f"Supported Qualities: {device_info['supported_qualities']}")
        print(f"Current Quality: {device_info['current_quality']}")
        
        # Test content compatibility
        test_content = content_library[0]  # Use first content item
        compatibility = device.check_compatibility(test_content)
        print(f"Compatibility with '{test_content.title}': {compatibility}")
        
        # Test streaming
        stream_result = device.stream_content(test_content)
        print(f"Stream Result: {stream_result}")
        
        # Test quality adjustment
        if "hd" in device.supported_qualities:
            print(f"Quality Adjustment: {device.adjust_quality('hd')}")
        
        # Device-specific features
        if hasattr(device, 'voice_command'):
            print(f"Voice Command: {device.voice_command('play music')}")
        if hasattr(device, 'toggle_data_saver'):
            print(f"Data Saver: {device.toggle_data_saver()}")
        
        # Optimize quality
        optimal_quality = device.get_optimal_quality()
        print(f"Optimal Quality: {optimal_quality}")


def demonstrate_user_features(users, devices, content_library):
    """Demonstrate user management features"""
    print("\n" + "="*60)
    print("DEMONSTRATING USER MANAGEMENT FEATURES")
    print("="*60)
    
    for user in users:
        print(f"\nUser: {user.username} ({user.subscription_tier})")
        
        # Register devices
        max_devices = user.max_devices
        print(f"Max devices allowed: {max_devices}")
        
        for i, device in enumerate(devices[:max_devices]):
            result = user.register_device(device)
            print(f"Register device {i+1}: {result}")
        
        # Try to register one more device (should fail for free users)
        if len(devices) > max_devices:
            result = user.register_device(devices[max_devices])
            print(f"Register extra device: {result}")
        
        # Show user info
        user_info = user.get_user_info()
        print(f"Registered devices: {len(user_info['registered_devices'])}")
        
        # Test content access
        for content in content_library[:3]:  # Test first 3 content items
            can_access = user._can_access_content(content)
            print(f"Can access '{content.title}': {can_access}")
        
        # Test parental controls
        if user.subscription_tier == SubscriptionTier.FAMILY:
            result = user.enable_parental_controls("PG", ["Horror", "Thriller"])
            print(f"Parental Controls: {result}")
        
        # Show analytics
        analytics = user.get_watch_analytics()
        print(f"Total watch time: {analytics['total_watch_time_hours']:.1f} hours")


def demonstrate_platform_features(platform, users, devices, content_library):
    """Demonstrate streaming platform features"""
    print("\n" + "="*60)
    print("DEMONSTRATING STREAMING PLATFORM FEATURES")
    print("="*60)
    
    # Add content to platform
    for content in content_library:
        result = platform.add_content(content)
        print(f"Add content: {result}")
    
    # Register users
    for user in users:
        result = platform.register_user(user)
        print(f"Register user: {result}")
    
    # Register devices
    for device in devices:
        result = platform.register_device(device)
        print(f"Register device: {result}")
    
    # Test streaming sessions
    user = users[0]  # Premium user
    device = devices[0]  # SmartTV
    content = content_library[0]  # Movie
    
    # Start streaming session
    session_result = platform.start_streaming_session(
        user.user_id, content.content_id, device.device_id
    )
    print(f"\nStart streaming: {session_result}")
    
    # End streaming session
    session_id = list(platform.streaming_sessions.keys())[0]
    end_result = platform.end_streaming_session(session_id, 45)
    print(f"End streaming: {end_result}")
    
    # Get recommendations
    recommendations = platform.get_content_recommendations(user.user_id, 5)
    print(f"\nRecommendations for {user.username}:")
    for i, rec in enumerate(recommendations, 1):
        print(f"{i}. {rec.title} ({rec.__class__.__name__})")
    
    # Search content
    search_results = platform.search_content("matrix", "movie")
    print(f"\nSearch results for 'matrix': {len(search_results)} found")
    
    # Get popular content
    popular_content = platform.get_popular_content(3)
    print(f"\nPopular content:")
    for content, score in popular_content:
        print(f"- {content.title}: Score {score}")
    
    # Platform analytics
    analytics = platform.get_platform_analytics()
    print(f"\nPlatform Analytics:")
    print(f"Total users: {analytics['total_users']}")
    print(f"Total content: {analytics['total_content']}")
    print(f"Total streaming hours: {analytics['total_streaming_hours']:.1f}")
    
    # Content statistics
    stats = platform.get_content_statistics()
    print(f"\nContent Statistics:")
    print(f"By type: {stats['by_type']}")
    print(f"By premium: {stats['by_premium']}")
    print(f"Total file size: {stats['total_file_size_gb']:.1f} GB")


def demonstrate_polymorphism():
    """Demonstrate polymorphism in action"""
    print("\n" + "="*60)
    print("DEMONSTRATING POLYMORPHISM")
    print("="*60)
    
    # Create content of different types
    content_items = [
        Movie("M004", "Polymorphism Demo", "Demo movie", 1024.0, 120, "HD", "Demo", "Demo Director", False),
        TVShow("TV003", "Polymorphism Show", "Demo show", 256.0, 1, 5, 30, "Demo", False),
        Podcast("P003", "Polymorphism Cast", "Demo podcast", 64.0, 1, 20, False, "Demo Host", False),
        Music("MU004", "Polymorphism Song", "Demo song", 16.0, "Demo Artist", "Demo Album", 3.5, False, "Demo", False)
    ]
    
    # Demonstrate polymorphic behavior
    print("Polymorphic play() method calls:")
    for content in content_items:
        result = content.play()
        print(f"{content.__class__.__name__}: {result}")
    
    print("\nPolymorphic duration calculations:")
    for content in content_items:
        duration = content.get_duration()
        print(f"{content.__class__.__name__}: {duration}")
    
    print("\nPolymorphic streaming cost calculations:")
    for content in content_items:
        cost = content.calculate_streaming_cost("standard")
        print(f"{content.__class__.__name__}: ${cost:.4f}")
    
    # Demonstrate device polymorphism
    devices = [
        SmartTV("D009", "Demo TV", "50inch"),
        Laptop("D010", "Demo Laptop", "14inch"),
        Mobile("D011", "Demo Mobile", "5inch"),
        SmartSpeaker("D012", "Demo Speaker", "standard")
    ]
    
    print("\nPolymorphic device streaming:")
    test_content = content_items[0]  # Use movie for testing
    
    for device in devices:
        device.connect()
        result = device.stream_content(test_content)
        print(f"{device.__class__.__name__}: {result}")


def main():
    """Main demonstration function"""
    print("MEDIA STREAMING PLATFORM DEMONSTRATION")
    print("="*60)
    
    # Create sample data
    content_library = create_sample_content()
    devices = create_sample_devices()
    users = create_sample_users()
    
    # Create streaming platform
    platform = StreamingPlatform("StreamFlix")
    print(f"\nCreated streaming platform: {platform.platform_name}")
    
    # Demonstrate features
    demonstrate_content_features(content_library)
    demonstrate_device_features(devices, content_library)
    demonstrate_user_features(users, devices, content_library)
    demonstrate_platform_features(platform, users, devices, content_library)
    demonstrate_polymorphism()
    
    print("\n" + "="*60)
    print("DEMONSTRATION COMPLETED SUCCESSFULLY!")
    print("="*60)
    print("\nThe media streaming platform demonstrates:")
    print("- Abstract base classes with abstract and concrete methods")
    print("- Polymorphism through method overriding")
    print("- Content management with different media types")
    print("- Device management with various streaming capabilities")
    print("- User management with subscription tiers and parental controls")
    print("- Platform orchestration using polymorphism")
    print("- Content recommendations and analytics")
    print("- Quality optimization and device compatibility")


if __name__ == "__main__":
    main()
