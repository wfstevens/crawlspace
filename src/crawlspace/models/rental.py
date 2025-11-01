"""Rental listing data models."""

from pydantic import BaseModel, HttpUrl


class RentalListing(BaseModel):
    """Model for a rental listing."""

    address: str
    price: float
    bedrooms: int
    bathrooms: float
    url: HttpUrl
    description: str | None = None
