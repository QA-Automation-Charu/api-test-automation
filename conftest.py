import pytest
import requests

from config import BASE_URL, AUTH_USERNAME, AUTH_PASSWORD, REQUEST_TIMEOUT


@pytest.fixture(scope="session")
def base_url():
    return BASE_URL


@pytest.fixture(scope="session")
def auth_token(base_url):
    """Generates a valid auth token once per test session (used for PUT/PATCH/DELETE)."""
    payload = {"username": AUTH_USERNAME, "password": AUTH_PASSWORD}
    response = requests.post(f"{base_url}/auth", json=payload, timeout=REQUEST_TIMEOUT)
    assert response.status_code == 200, "Auth request failed — cannot proceed with token-based tests"
    token = response.json().get("token")
    assert token, "No token returned from /auth"
    return token


@pytest.fixture
def sample_booking_payload():
    """A valid booking payload used across create/update tests."""
    return {
        "firstname": "Jim",
        "lastname": "Brown",
        "totalprice": 111,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2026-09-01",
            "checkout": "2026-09-10",
        },
        "additionalneeds": "Breakfast",
    }


@pytest.fixture
def created_booking(base_url, sample_booking_payload):
    """
    Creates a booking before the test runs, yields its id + data,
    then deletes it afterward so tests don't leave stale data behind.
    Note: cleanup here uses a fresh token in case auth_token wasn't
    requested by the test itself.
    """
    response = requests.post(f"{base_url}/booking", json=sample_booking_payload, timeout=REQUEST_TIMEOUT)
    assert response.status_code == 200, "Failed to create booking for test setup"
    body = response.json()
    booking_id = body["bookingid"]

    yield booking_id, body["booking"]

    # Teardown: get a token and delete the booking
    auth_resp = requests.post(
        f"{base_url}/auth",
        json={"username": AUTH_USERNAME, "password": AUTH_PASSWORD},
        timeout=REQUEST_TIMEOUT,
    )
    token = auth_resp.json().get("token")
    if token:
        requests.delete(
            f"{base_url}/booking/{booking_id}",
            headers={"Cookie": f"token={token}"},
            timeout=REQUEST_TIMEOUT,
        )
