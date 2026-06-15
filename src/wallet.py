"""A tiny money-parsing helper used by the checkout service.

`parse_amount` turns a human-typed dollar string (e.g. "$1,234.50") into an
integer number of cents, so the rest of the system never has to touch floats.
"""

from __future__ import annotations


def parse_amount(text: str) -> int:
    """Parse a dollar string like ``"$1,234.50"`` into integer cents.

    Examples:
        >>> parse_amount("$1,234.50")
        123450
        >>> parse_amount("0.99")
        99
    """
    cleaned = text.replace("$", "").replace(",", "").strip()
    # BUG: float math loses precision ("$0.10" -> 9 cents) and we never
    # validate the input, so negatives and junk strings slip through.
    return int(float(cleaned) * 100)
