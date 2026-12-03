
# Imports
import os
import pytest
import requests
from urllib.parse import urlencode

# Constants
BASE = "http://127.0.0.1:8000"
USERS_ENDPOINT = f"{BASE}/users"


# Helper function
def get_users_with_params(username, password):
    params = {"username": username, "password": password}
    url = f"{USERS_ENDPOINT}?{urlencode(params)}"
    return requests.get(url, timeout=5)


# Invalid credentials test
def test_users_bad_credentials():
    # Arrange and Act
    resp = get_users_with_params("notadmin", "wrongpass")

    # Assert
    assert resp.status_code == 401


# Environment variable
ADMIN_PASSWORD = os.environ.get("ADMIN_PASSWORD")


# Valid credentials test
@pytest.mark.skipif(not ADMIN_PASSWORD, reason="ADMIN_PASSWORD not set")
def test_users_admin_login():
    # Arrange and Act
    resp = get_users_with_params("admin", ADMIN_PASSWORD)

    # Assert
    assert resp.status_code == 200
