"""Unit tests for the EmotionDetection package."""

import unittest
from unittest.mock import Mock, patch

from EmotionDetection import emotion_detector


class TestEmotionDetector(unittest.TestCase):
    """Verify all dominant emotion categories and invalid input handling."""

    def _mock_emotion_response(self, scores):
        response = Mock()
        response.status_code = 200
        response.json.return_value = {
            "emotionPredictions": [{"emotion": scores}]
        }
        return response

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_joy(self, mock_post):
        mock_post.return_value = self._mock_emotion_response({
            "anger": 0.01, "disgust": 0.02, "fear": 0.03,
            "joy": 0.90, "sadness": 0.04,
        })
        result = emotion_detector("I am so happy I am doing this")
        self.assertEqual(result["dominant_emotion"], "joy")
        self.assertEqual(
            set(result),
            {"anger", "disgust", "fear", "joy", "sadness", "dominant_emotion"},
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_anger(self, mock_post):
        mock_post.return_value = self._mock_emotion_response({
            "anger": 0.91, "disgust": 0.01, "fear": 0.02,
            "joy": 0.03, "sadness": 0.03,
        })
        self.assertEqual(
            emotion_detector("I hate working long hours")["dominant_emotion"],
            "anger",
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_disgust(self, mock_post):
        mock_post.return_value = self._mock_emotion_response({
            "anger": 0.01, "disgust": 0.91, "fear": 0.02,
            "joy": 0.03, "sadness": 0.03,
        })
        self.assertEqual(
            emotion_detector("This is disgusting")["dominant_emotion"],
            "disgust",
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_fear(self, mock_post):
        mock_post.return_value = self._mock_emotion_response({
            "anger": 0.01, "disgust": 0.02, "fear": 0.91,
            "joy": 0.03, "sadness": 0.03,
        })
        self.assertEqual(
            emotion_detector("I am afraid")["dominant_emotion"], "fear"
        )

    @patch("EmotionDetection.emotion_detection.requests.post")
    def test_dominant_sadness(self, mock_post):
        mock_post.return_value = self._mock_emotion_response({
            "anger": 0.01, "disgust": 0.02, "fear": 0.03,
            "joy": 0.03, "sadness": 0.91,
        })
        self.assertEqual(
            emotion_detector("I am sad")["dominant_emotion"], "sadness"
        )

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
