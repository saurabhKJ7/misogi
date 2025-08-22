#!/usr/bin/env python3
"""
Basic test file to verify core functionality of the media streaming platform.
"""

from models import (
    Movie, TVShow, Podcast, Music,
    SmartTV, Laptop, Mobile, SmartSpeaker,
    User, SubscriptionTier, StreamingPlatform
)


def test_media_content():
    """Test basic media content functionality"""
    print("Testing Media Content...")
    
    # Test Movie
    movie = Movie("M001", "Test Movie", "Test description", 1024.0, 120, "HD", "Action", "Test Director", False)
    assert movie.title == "Test Movie"
    assert movie.get_duration().total_seconds() == 120 * 60
    assert movie.get_file_size() == 1024.0
    assert movie.calculate_streaming_cost("standard") > 0
    
    # Test TVShow
    tvshow = TVShow("TV001", "Test Show", "Test description", 512.0, 2, 10, 45, "Comedy", False)
    assert tvshow.seasons == 2
    assert tvshow.episodes_per_season == 10
    assert tvshow.get_duration().total_seconds() == 45 * 60
    
    # Test Podcast
    podcast = Podcast("P001", "Test Podcast", "Test description", 128.0, 1, 30, True, "Test Host", False)
    assert podcast.episode_number == 1
    assert podcast.transcript_available == True
    
    # Test Music
    music = Music("MU001", "Test Song", "Test description", 32.0, "Test Artist", "Test Album", 3.5, True, "Pop", False)
    assert music.artist == "Test Artist"
    assert music.album == "Test Album"
    
    print("✅ Media Content tests passed")


def test_devices():
    """Test basic device functionality"""
    print("Testing Devices...")
    
    # Test SmartTV
    tv = SmartTV("D001", "Test TV", "55inch")
    assert tv.device_type == "SmartTV"
    assert "4k" in tv.supported_qualities
    assert tv.connect() == "SmartTV Test TV connected successfully with 55inch screen"
    
    # Test Laptop
    laptop = Laptop("D002", "Test Laptop", "15inch")
    assert laptop.device_type == "Laptop"
    assert laptop.headphone_support == True
    
    # Test Mobile
    mobile = Mobile("D003", "Test Mobile", "6inch")
    assert mobile.device_type == "Mobile"
    assert mobile.battery_optimization == True
    
    # Test SmartSpeaker
    speaker = SmartSpeaker("D004", "Test Speaker", "high")
    assert speaker.device_type == "SmartSpeaker"
    assert speaker.voice_control == True
    
    print("✅ Device tests passed")


def test_users():
    """Test basic user functionality"""
    print("Testing Users...")
    
    # Test Free user
    free_user = User("U001", "test_user", "test@example.com", SubscriptionTier.FREE)
    assert free_user.max_devices == 1
    assert free_user.subscription_tier == SubscriptionTier.FREE
    
    # Test Premium user
    premium_user = User("U002", "premium_user", "premium@example.com", SubscriptionTier.PREMIUM)
    assert premium_user.max_devices == 3
    
    # Test Family user
    family_user = User("U003", "family_user", "family@example.com", SubscriptionTier.FAMILY)
    assert family_user.max_devices == 6
    
    print("✅ User tests passed")


def test_platform():
    """Test basic platform functionality"""
    print("Testing Platform...")
    
    platform = StreamingPlatform("TestPlatform")
    assert platform.platform_name == "TestPlatform"
    assert len(platform.content_library) == 0
    assert len(platform.users) == 0
    
    # Test content addition
    movie = Movie("M001", "Test Movie", "Test description", 1024.0, 120, "HD", "Action", "Test Director", False)
    result = platform.add_content(movie)
    assert "added successfully" in result
    assert len(platform.content_library) == 1
    
    # Test user registration
    user = User("U001", "test_user", "test@example.com", SubscriptionTier.FREE)
    result = platform.register_user(user)
    assert "registered successfully" in result
    assert len(platform.users) == 1
    
    print("✅ Platform tests passed")


def test_polymorphism():
    """Test polymorphism functionality"""
    print("Testing Polymorphism...")
    
    # Create different content types
    content_items = [
        Movie("M001", "Test Movie", "Test description", 1024.0, 120, "HD", "Action", "Test Director", False),
        TVShow("TV001", "Test Show", "Test description", 512.0, 2, 10, 45, "Comedy", False),
        Podcast("P001", "Test Podcast", "Test description", 128.0, 1, 30, True, "Test Host", False),
        Music("MU001", "Test Song", "Test description", 32.0, "Test Artist", "Test Album", 3.5, True, "Pop", False)
    ]
    
    # Test polymorphic play method
    for content in content_items:
        play_result = content.play()
        assert "Playing" in play_result
        assert content.title in play_result
    
    # Test polymorphic duration method
    for content in content_items:
        duration = content.get_duration()
        assert duration.total_seconds() > 0
    
    # Test polymorphic streaming cost
    for content in content_items:
        cost = content.calculate_streaming_cost("standard")
        assert cost > 0
    
    print("✅ Polymorphism tests passed")


def main():
    """Run all tests"""
    print("Running Media Streaming Platform Tests...")
    print("=" * 50)
    
    try:
        test_media_content()
        test_devices()
        test_users()
        test_platform()
        test_polymorphism()
        
        print("\n" + "=" * 50)
        print("🎉 ALL TESTS PASSED SUCCESSFULLY!")
        print("=" * 50)
        print("\nThe media streaming platform is working correctly!")
        print("You can now run the full demo with: python demo.py")
        
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        raise


if __name__ == "__main__":
    main()
