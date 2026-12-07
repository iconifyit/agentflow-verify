"""Beta component: URL slug normalization. UNIMPLEMENTED."""


def normalize(title):
    """Return a URL slug for a title.

    Lowercase, spaces and underscores become single hyphens, characters
    outside [a-z0-9-] are dropped, and leading/trailing hyphens are removed.
    An empty result is invalid.
    """
    raise NotImplementedError
