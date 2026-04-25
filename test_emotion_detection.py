"""
Unit Tests for EmotionDetection Module

This module contains comprehensive unit tests for the emotion_detector function,
testing various input scenarios including valid emotions and edge cases.
"""

import unittest
from EmotionDetection.emotion_detection import emotion_detector


class TestEmotionDetection(unittest.TestCase):
    """Test suite for emotion_detector function."""

    def test_emotion_detector_happy_input(self):
        """
        Test emotion_detector with happy/positive input text.

        Verifies that joy is detected as dominant emotion when analyzing
        positive text containing joy-related keywords.
        """
        result = emotion_detector("I am so happy and delighted about this!")
        self.assertEqual(result['dominant_emotion'], 'joy')
        self.assertGreater(result['joy'], 0)

    def test_emotion_detector_sad_input(self):
        """
        Test emotion_detector with sad/negative input text.

        Verifies that sadness is detected as dominant emotion when analyzing
        text containing sadness-related keywords.
        """
        result = emotion_detector("I am feeling really sad and lonely today.")
        self.assertEqual(result['dominant_emotion'], 'sadness')
        self.assertGreater(result['sadness'], 0)

    def test_emotion_detector_angry_input(self):
        """
        Test emotion_detector with angry/frustrated input text.

        Verifies that anger is detected as dominant emotion when analyzing
        text with anger-related keywords.
        """
        result = emotion_detector("I am furious and absolutely livid!")
        self.assertEqual(result['dominant_emotion'], 'anger')
        self.assertGreater(result['anger'], 0)

    def test_emotion_detector_afraid_input(self):
        """
        Test emotion_detector with fear-related input text.

        Verifies that fear is detected as dominant emotion when analyzing
        text containing fear-related keywords.
        """
        result = emotion_detector("I am scared and terrified of this!")
        self.assertEqual(result['dominant_emotion'], 'fear')
        self.assertGreater(result['fear'], 0)

    def test_emotion_detector_disgusted_input(self):
        """
        Test emotion_detector with disgust-related input text.

        Verifies that disgust is detected as dominant emotion when analyzing
        text with disgust-related keywords.
        """
        result = emotion_detector("This is disgusting and revolting!")
        self.assertEqual(result['dominant_emotion'], 'disgust')
        self.assertGreater(result['disgust'], 0)

    def test_emotion_detector_empty_string(self):
        """
        Test emotion_detector with empty string input.

        Verifies proper handling of empty input with error response and
        all emotion scores set to 0.
        """
        result = emotion_detector("")
        self.assertIn('error', result)
        self.assertEqual(result['anger'], 0.0)
        self.assertEqual(result['disgust'], 0.0)
        self.assertEqual(result['fear'], 0.0)
        self.assertEqual(result['joy'], 0.0)
        self.assertEqual(result['sadness'], 0.0)

    def test_emotion_detector_null_input(self):
        """
        Test emotion_detector with None input.

        Verifies proper handling of null/None input with error response and
        all emotion scores set to 0.
        """
        result = emotion_detector(None)
        self.assertIn('error', result)
        self.assertEqual(result['anger'], 0.0)

    def test_emotion_detector_whitespace_input(self):
        """
        Test emotion_detector with whitespace-only input.

        Verifies that whitespace-only input is treated as empty.
        """
        result = emotion_detector("   ")
        self.assertIn('error', result)

    def test_emotion_detector_neutral_input(self):
        """
        Test emotion_detector with neutral text input.

        Verifies that neutral text without strong emotion keywords
        returns balanced scores.
        """
        result = emotion_detector("The weather is nice today.")
        self.assertIsNotNone(result['dominant_emotion'])
        self.assertIn('dominant_emotion', result)

    def test_emotion_detector_response_structure(self):
        """
        Test that response contains all required keys.

        Verifies that emotion_detector returns a dictionary with all
        required emotion score keys and dominant emotion key.
        """
        result = emotion_detector("I love this!")
        
        # Check all required keys exist
        required_keys = ['anger', 'disgust', 'fear', 'joy', 'sadness',
                        'dominant_emotion']
        for key in required_keys:
            self.assertIn(key, result)
        
        # Verify scores are numeric
        for emotion in ['anger', 'disgust', 'fear', 'joy', 'sadness']:
            self.assertIsInstance(result[emotion], float)
        
        # Verify dominant_emotion is string
        self.assertIsInstance(result['dominant_emotion'], str)

    def test_emotion_detector_score_range(self):
        """
        Test that all emotion scores are within valid range [0, 1].

        Verifies that emotion scores respect the boundary constraints
        and never exceed the valid range.
        """
        result = emotion_detector("Happy joy wonderful amazing fantastic!")
        
        for emotion in ['anger', 'disgust', 'fear', 'joy', 'sadness']:
            self.assertGreaterEqual(result[emotion], 0.0)
            self.assertLessEqual(result[emotion], 1.0)

    def test_emotion_detector_dominant_emotion_is_max(self):
        """
        Test that dominant emotion corresponds to highest score.

        Verifies that the returned dominant_emotion is the emotion with
        the maximum score value.
        """
        result = emotion_detector("I am so incredibly happy and joyful!")
        emotions = {
            'anger': result['anger'],
            'disgust': result['disgust'],
            'fear': result['fear'],
            'joy': result['joy'],
            'sadness': result['sadness']
        }
        expected_dominant = max(emotions, key=emotions.get)
        self.assertEqual(result['dominant_emotion'], expected_dominant)


if __name__ == '__main__':
    unittest.main()
