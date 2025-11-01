"""Pytest configuration and shared fixtures."""

import pytest


@pytest.fixture
def sample_rental_data() -> dict:
    """Sample rental listing data for testing."""
    return {
        "address": "123 Main St",
        "price": 2000.0,
        "bedrooms": 2,
        "bathrooms": 1.0,
        "url": "https://example.com/listing/123",
        "description": "Beautiful apartment in downtown",
    }


@pytest.fixture
def temp_data_dir(tmp_path):
    """Temporary directory for test data."""
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    return data_dir
