import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10


def test_get_existing_post_returns_expected_fields():
    response = requests.get(f"{BASE_URL}/posts/1", timeout=TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert body["id"] == 1
    assert isinstance(body["title"], str)
    assert body["title"]


def test_get_missing_post_returns_empty_object():
    response = requests.get(f"{BASE_URL}/posts/999999", timeout=TIMEOUT)

    assert response.status_code == 404
    assert response.json() == {}


def test_get_posts_returns_a_list():
    response = requests.get(f"{BASE_URL}/posts", timeout=TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert isinstance(body, list)
    assert len(body) > 0
    assert all("id" in post and "title" in post for post in body)


def test_create_post_returns_submitted_payload():
    payload = {
        "title": "QA API automation",
        "body": "Practice POST request validation",
        "userId": 1,
    }
    response = requests.post(f"{BASE_URL}/posts", json=payload, timeout=TIMEOUT)

    assert response.status_code == 201
    body = response.json()
    assert body["title"] == payload["title"]
    assert body["body"] == payload["body"]
    assert body["userId"] == payload["userId"]
    assert "id" in body
