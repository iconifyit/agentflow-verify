"""Alpha component: per-seat price bands."""


def band_for_seats(seats: int) -> str:
    """Return the pricing band name for a seat count.

    Bands: 1-9 -> "starter", 10-49 -> "team", 50+ -> "enterprise".
    A seat count below 1 is invalid.

    Args:
        seats: The number of seats on the subscription.

    Returns:
        The band name: "starter", "team" or "enterprise".

    Raises:
        ValueError: If seats is below 1.
    """
    if seats < 1:
        raise ValueError(f"seat count must be at least 1, got {seats}")
    if seats < 10:
        return "starter"
    if seats < 50:
        return "team"
    return "enterprise"
