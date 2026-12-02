import os
from urllib.parse import quote

import requests
from dotenv import load_dotenv

load_dotenv()

# Accept pasted URLs with or without a trailing slash: the backend URL is
# used without one, the sentiment analyzer URL with one.
backend_url = os.getenv(
    'backend_url', default="http://localhost:3030").rstrip('/')
sentiment_analyzer_url = os.getenv(
    'sentiment_analyzer_url',
    default="http://localhost:5050/").rstrip('/') + '/'


def get_request(endpoint, **kwargs):
    """GET a backend endpoint, with any keyword arguments as URL params."""
    request_url = backend_url + endpoint
    print("GET from {} ".format(request_url))
    try:
        # Call get method of requests library with URL and parameters
        response = requests.get(request_url, params=kwargs)
        return response.json()
    except Exception as err:
        # If any error occurs
        print(f"Network exception occurred: {err}")


def analyze_review_sentiments(text):
    """Ask the sentiment analyzer microservice to rate a review's text."""
    # Encode the text so spaces, slashes and ? in reviews are safe in a URL
    request_url = sentiment_analyzer_url + "analyze/" + quote(text, safe="")
    try:
        # Call get method of requests library with URL and parameters
        response = requests.get(request_url)
        return response.json()
    except Exception as err:
        print(f"Unexpected {err=}, {type(err)=}")
        print("Network exception occurred")


def post_review(data_dict):
    """POST a review to the backend's insert_review endpoint."""
    request_url = backend_url + "/insert_review"
    try:
        response = requests.post(request_url, json=data_dict)
        print(response.json())
        return response.json()
    except Exception as err:
        print(f"Network exception occurred: {err}")
