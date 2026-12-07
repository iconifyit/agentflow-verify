"""Beta component: URL slug normalization."""

from __future__ import annotations

import re

# A run of whitespace or underscores is one separator, however long or mixed.
_SEPARATOR_RUN = re.compile(r"[\s_]+")

# Everything a slug may not contain, evaluated after lowercasing.
_DISALLOWED_CHARACTER = re.compile(r"[^a-z0-9-]")


def normalize(title: str) -> str:
    """Return a URL slug for a title.

    Lowercase, spaces and underscores become single hyphens, characters
    outside [a-z0-9-] are dropped, and leading/trailing hyphens are removed.
    An empty result is invalid.

    The step order is forced by that contract rather than chosen. Lowercasing
    precedes the drop so uppercase letters survive, and separators become
    hyphens before the drop so they are converted rather than discarded.

    Args:
        title: The human-readable title to convert.

    Returns:
        The slug, containing only characters in [a-z0-9-] and bounded by no
        leading or trailing hyphen.

    Raises:
        ValueError: If the title carries no slug-eligible character and so
            normalizes to an empty slug.

    Example:
        >>> normalize("Hello World")
        'hello-world'
    """
    hyphenated = _SEPARATOR_RUN.sub("-", title.lower())
    slug = _DISALLOWED_CHARACTER.sub("", hyphenated).strip("-")
    if not slug:
        raise ValueError(f"title does not normalize to a slug: {title!r}")
    return slug
