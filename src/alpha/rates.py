"""Alpha component: per-seat price bands. UNIMPLEMENTED."""


def band_for_seats(seats):
    """Return the pricing band name for a seat count.

    Bands: 1-9 -> "starter", 10-49 -> "team", 50+ -> "enterprise".
    A seat count below 1 is invalid.
    """
    raise NotImplementedError
