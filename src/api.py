
"""
API wrapper for the Chuck Norris Jokes API.

This module provides the ChuckNorrisAPI class, which fetches random jokes from
https://api.chucknorris.io. It is designed to be testable and easily mockable.
"""

from typing import Optional
import requests


class ChuckNorrisAPI:
    """
    Wrapper for the Chuck Norris Jokes API (https://api.chucknorris.io).

    Provides a method to fetch a random joke as a string. Optionally accepts a
    requests.Session for testability and connection reuse.
    """

    BASE_URL = "https://api.chucknorris.io/jokes/random"

    def __init__(self, session: Optional[requests.Session] = None):
        """
        Initialize the API wrapper.

        Args:
            session (Optional[requests.Session]): Optional session for HTTP requests.
        """
        self.session = session or requests.Session()

    def get_random_joke(self, category: Optional[str] = None) -> str:
        """
        Fetch a random Chuck Norris joke as a string.

        Args:
            category (Optional[str]): Optional category for the joke (see API docs).

        Returns:
            str: The joke text from the API response.

        Raises:
            requests.RequestException: On network or HTTP errors.
            KeyError: If the response JSON does not contain the expected 'value' field.
        """
        params = {"category": category} if category else None
        resp = self.session.get(self.BASE_URL, params=params, timeout=5)
        resp.raise_for_status()
        data = resp.json()
        try:
            return data["value"]
        except KeyError as e:
            raise KeyError("API response did not contain 'value' field: {}".format(data)) from e

import requests # Need to install this library

def get_chuck_norris_joke_real():
    """Fetches a joke from the actual API."""
    try:
        # Make a GET request to the API
        response = requests.get("https://api.chucknorris.io/jokes/random")
        response.raise_for_status() # Raise an exception for bad status codes (4xx or 5xx)
        
        # Parse the JSON response
        data = response.json()
        
        # The joke is usually in the 'value' field
        return data.get("value", "Could not fetch a joke.")
        
    except requests.RequestException as e:
        return f"Error fetching joke: {e}"

# You would then call this real function in the play_game loop.