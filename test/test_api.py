def test_get_random_joke_keyerror():
    """Test that get_random_joke raises KeyError if 'value' is missing in response."""
    fake_response = Mock()
    fake_response.json.return_value = {"not_value": "no joke here"}
    fake_response.raise_for_status = Mock()

    with patch("requests.Session.get", return_value=fake_response):
        api = ChuckNorrisAPI()
        with pytest.raises(KeyError):
            api.get_random_joke()
import pytest
from unittest.mock import patch, Mock
from src.api import ChuckNorrisAPI


def test_get_random_joke_success():
    """Test that get_random_joke returns the joke from the mocked API response."""
    fake_response = Mock()
    fake_response.json.return_value = {"value": "Chuck Norris counted to infinity. Twice."}
    fake_response.raise_for_status = Mock()

    with patch("requests.Session.get", return_value=fake_response) as mock_get:
        api = ChuckNorrisAPI()
        joke = api.get_random_joke()
        assert joke == "Chuck Norris counted to infinity. Twice."
        mock_get.assert_called_once()


def test_get_random_joke_network_error():
    """Test that get_random_joke raises on network error."""
    with patch("requests.Session.get", side_effect=Exception("Network error")):
        api = ChuckNorrisAPI()
        with pytest.raises(Exception):
            api.get_random_joke()
