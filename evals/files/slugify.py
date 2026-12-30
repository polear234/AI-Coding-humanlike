"""Utilities for producing URL-friendly slugs from human-readable titles.

This module provides a deterministic slugification pipeline: Unicode
normalization, ASCII transliteration, lowercasing, token extraction, and
length limiting.
"""

import re
import unicodedata


def slugify(text: str, max_length: int = 60) -> str:
    """Convert arbitrary title text into a lowercase ASCII slug.

    Non-ASCII characters are normalized and transliterated where possible.
    Punctuation is discarded and remaining words are joined with hyphens.

    Args:
        text: The title to convert.
        max_length: Maximum length of the returned slug.

    Returns:
        A lowercase hyphen-separated slug.

    Raises:
        TypeError: If text is not a string.
        ValueError: If max_length is not a positive integer.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")
    if isinstance(max_length, bool) or not isinstance(max_length, int):
        raise TypeError("max_length must be an integer")
    if max_length <= 0:
        raise ValueError("max_length must be positive")

    normalized = unicodedata.normalize("NFKD", text)
    ascii_text = normalized.encode("ascii", "ignore").decode("ascii")
    tokens = re.findall(r"[A-Za-z0-9]+", ascii_text.lower())
    if not tokens:
        return ""

    slug = "-".join(tokens)
    if len(slug) <= max_length:
        return slug
    return slug[:max_length].rstrip("-")
