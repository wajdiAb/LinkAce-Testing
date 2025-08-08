import requests

API_URL = "http://localhost/api/bookmarks"

API_TOKEN = "1|T8tXpYRqFKS2T31SY8UkFb05Ss291mKI5hSkVvOV9629827c"   # Replace with your real token

def test_get_bookmarks():
    headers = {
        "Accept": "application/json",
        "Authorization": f"Bearer {API_TOKEN}",
    }
    response = requests.get(API_URL, headers=headers)
    assert response.status_code == 200
    data = response.json()
    assert "data" in data  # LinkAce returns bookmarks under the 'data' key
    # Optionally, check that the data is a list
    assert isinstance(data["data"], list)
