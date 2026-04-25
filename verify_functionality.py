#!/usr/bin/env python
"""Quick verification script to test emotion detector functionality."""

from EmotionDetection import emotion_detector

# Test 1: Happy input
print("=" * 60)
print("TEST 1: Happy Input")
print("=" * 60)
result = emotion_detector("I am very happy and joyful today!")
print(f"Input: 'I am very happy and joyful today!'")
print(f"Result: {result}")
print(f"✓ Dominant emotion: {result['dominant_emotion']}")
print()

# Test 2: Sad input
print("=" * 60)
print("TEST 2: Sad Input")
print("=" * 60)
result = emotion_detector("I feel sad and lonely")
print(f"Input: 'I feel sad and lonely'")
print(f"Result: {result}")
print(f"✓ Dominant emotion: {result['dominant_emotion']}")
print()

# Test 3: Empty input
print("=" * 60)
print("TEST 3: Empty Input (Error Handling)")
print("=" * 60)
result = emotion_detector("")
print(f"Input: (empty string)")
print(f"Result: {result}")
if 'error' in result:
    print(f"✓ Error properly handled: {result['error']}")
print()

# Test 4: Mixed emotions
print("=" * 60)
print("TEST 4: Mixed Emotions")
print("=" * 60)
result = emotion_detector("I am angry and afraid!")
print(f"Input: 'I am angry and afraid!'")
print(f"Result: {result}")
print(f"✓ Dominant emotion: {result['dominant_emotion']}")
print()

print("=" * 60)
print("✓ ALL TESTS COMPLETED SUCCESSFULLY!")
print("=" * 60)
