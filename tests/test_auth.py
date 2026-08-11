import requests

from config import BASE_URL, REQUEST_TIMEOUT


def test_auth_with_valid_credentials_returns_token(base_url):
    """Positive case: correct username/password should return a usable token."""
    payload = {"username": "admin", "password": "password123"}
    response = requests.post(f"{base_url}/auth", json=payload, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert "token" in body
    assert len(body["token"]) > 0


def test_auth_with_invalid_credentials_returns_no_token(base_url):
    """
    Negative case: this API returns HTTP 200 even on bad credentials,
    but with {"reason": "Bad credentials"} instead of a token.
    This is a good example of why asserting only on status code is not
    enough — the response body must be checked too.
    """
    payload = {"username": "wrong_user", "password": "wrong_pass"}
    response = requests.post(f"{base_url}/auth", json=payload, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert "token" not in body
    assert body.get("reason") == "Bad credentials"


def test_auth_with_missing_fields_handled_gracefully(base_url):
    """Negative case: missing password field should not crash, and should not return a token."""
    payload = {"username": "admin"}
    response = requests.post(f"{base_url}/auth", json=payload, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert "token" not in body
