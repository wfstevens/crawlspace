"""Tests for data models."""

from crawlspace.models.rental import RentalListing


def test_rental_listing_creation(sample_rental_data: dict) -> None:
    """Test creating a rental listing."""
    listing = RentalListing(**sample_rental_data)
    assert listing.address == "123 Main St"
    assert listing.price == 2000.0
    assert listing.bedrooms == 2
    assert listing.bathrooms == 1.0


def test_rental_listing_optional_description() -> None:
    """Test rental listing with no description."""
    listing = RentalListing(
        address="456 Oak Ave",
        price=1500.0,
        bedrooms=1,
        bathrooms=1.0,
        url="https://example.com/listing/456",
    )
    assert listing.description is None
