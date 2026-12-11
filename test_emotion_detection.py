"""Unit tests for the EmotionDetection package."""

import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Verify emotion scores and error handling."""

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_joy_and_all_scores(self, mock_post):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.01,
                    "disgust": 0.02,
                    "fear": 0.03,
                    "joy": 0.90,
                    "sadness": 0.04,
                }
            }]
        }
        mock_post.return_value = response

        result = emotion_detector("I am so happy I am doing this")

        self.assertEqual(result["dominant_emotion"], "joy")
        self.assertEqual(
            set(result),
            {"anger", "disgust", "fear", "joy", "sadness", "dominant_emotion"}
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_anger(self, mock_post):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "emotionPredictions": [{
                "emotion": {
                    "anger": 0.91,
                    "disgust": 0.01,
                    "fear": 0.02,
                    "joy": 0.03,
                    "sadness": 0.03,
                }
            }]
        }
        mock_post.return_value = response

        result = emotion_detector("I hate working long hours")
        self.assertEqual(result["dominant_emotion"], "anger")

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_bad_request_returns_none_values(self, mock_post):
        response = Mock()
        response.status_code = 400
        mock_post.return_value = response

        result = emotion_detector("invalid text")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["anger"])

    def test_blank_text_returns_none_values(self):
        result = emotion_detector("   ")
        self.assertIsNone(result["dominant_emotion"])
        self.assertIsNone(result["joy"])


if __name__ == "__main__":
    unittest.main()
