"""
Юнит-тесты для функции predict_message_mood с использованием mock.
"""

from unittest.mock import patch
from message_mood import predict_message_mood


def test_predict_message_mood_good() -> None:
    """Тест: значение выше good_threshold → 'отл'."""
    with patch("message_mood.SomeModel") as mock_model:
        instance = mock_model.return_value
        instance.predict.return_value = 0.9

        result = predict_message_mood("hello", bad_threshold=0.3, good_threshold=0.8)

        instance.predict.assert_called_once_with("hello")
        assert result == "отл"


def test_predict_message_mood_bad() -> None:
    """Тест: значение ниже bad_threshold → 'неуд'."""
    with patch("message_mood.SomeModel") as mock_model:
        instance = mock_model.return_value
        instance.predict.return_value = 0.1

        result = predict_message_mood("sad", bad_threshold=0.3, good_threshold=0.8)

        instance.predict.assert_called_once_with("sad")
        assert result == "неуд"


def test_predict_message_mood_norm_exact_boundaries() -> None:
    """Тест: значение точно на порогах → 'норм'."""
    with patch("message_mood.SomeModel") as mock_model:
        instance = mock_model.return_value
        instance.predict.return_value = 0.3
        assert predict_message_mood("neutral") == "норм"

        instance.predict.return_value = 0.8
        assert predict_message_mood("neutral2") == "норм"


def test_predict_message_mood_near_thresholds() -> None:
    """Тесты: значения чуть выше/ниже порогов → 'норм'."""
    with patch("message_mood.SomeModel") as mock_model:
        instance = mock_model.return_value
        instance.predict.return_value = 0.79
        assert predict_message_mood("almost good") == "норм"

        instance.predict.return_value = 0.31
        assert predict_message_mood("barely not bad") == "норм"
