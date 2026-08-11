import requests

from config import REQUEST_TIMEOUT


def test_create_booking_returns_expected_fields(base_url, sample_booking_payload):
    """Create a booking and verify the response echoes back the correct data."""
    response = requests.post(f"{base_url}/booking", json=sample_booking_payload, timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert "bookingid" in body
    assert body["booking"]["firstname"] == sample_booking_payload["firstname"]
    assert body["booking"]["lastname"] == sample_booking_payload["lastname"]
    assert body["booking"]["totalprice"] == sample_booking_payload["totalprice"]

    # cleanup
    requests.delete(f"{base_url}/booking/{body['bookingid']}", timeout=REQUEST_TIMEOUT)


def test_get_booking_by_id(base_url, created_booking):
    """Verify a created booking can be fetched back correctly by id."""
    booking_id, original_data = created_booking

    response = requests.get(f"{base_url}/booking/{booking_id}", timeout=REQUEST_TIMEOUT)

    assert response.status_code == 200
    body = response.json()
    assert body["firstname"] == original_data["firstname"]
    assert body["lastname"] == original_data["lastname"]


def test_update_booking_full(base_url, auth_token, created_booking):
    """PUT (full update) — every field must be provided, verify all are updated."""
    booking_id, _ = created_booking

    updated_payload = {
        "firstname": "James",
        "lastname": "Smith",
        "totalprice": 222,
        "depositpaid": False,
        "bookingdates": {"checkin": "2026-10-01", "checkout": "2026-10-05"},
        "additionalneeds": "Dinner",
    }
    response = requests.put(
        f"{base_url}/booking/{booking_id}",
        json=updated_payload,
        headers={"Cookie": f"token={auth_token}"},
        timeout=REQUEST_TIMEOUT,
    )

    assert response.status_code == 200
    body = response.json()
    assert body["firstname"] == "James"
    assert body["totalprice"] == 222


def test_update_booking_partial(base_url, auth_token, created_booking):
    """PATCH (partial update) — only the given fields should change, rest stay the same."""
    booking_id, original_data = created_booking

    response = requests.patch(
        f"{base_url}/booking/{booking_id}",
        json={"totalprice": 999},
        headers={"Cookie": f"token={auth_token}"},
        timeout=REQUEST_TIMEOUT,
    )

    assert response.status_code == 200
    body = response.json()
    assert body["totalprice"] == 999
    assert body["firstname"] == original_data["firstname"]  # unchanged


def test_delete_booking(base_url, auth_token, sample_booking_payload):
    """Delete a booking and verify it no longer exists (404 on subsequent GET)."""
    create_resp = requests.post(f"{base_url}/booking", json=sample_booking_payload, timeout=REQUEST_TIMEOUT)
    booking_id = create_resp.json()["bookingid"]

    delete_resp = requests.delete(
        f"{base_url}/booking/{booking_id}",
        headers={"Cookie": f"token={auth_token}"},
        timeout=REQUEST_TIMEOUT,
    )
    assert delete_resp.status_code in (200, 201)

    get_resp = requests.get(f"{base_url}/booking/{booking_id}", timeout=REQUEST_TIMEOUT)
    assert get_resp.status_code == 404
