# Imports
import os
import pytest
from weather.client import get_weather_temperature

# Skip condition
# Skip this test if the WEATHER_API_KEY is not present
# in the environment.
pytestmark = pytest.mark.skipif(
    "WEATHER_API_KEY" not in os.environ,
    reason="WEATHER_API_KEY not set"
)


# Integration test
def test_get_weather_real_api():
    # Arrange — API key configured in the environment

    # Act
    temp = get_weather_temperature()

    # Assert
    assert isinstance(temp, (int, float))
