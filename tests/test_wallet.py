"""Behavioural spec for ``parse_amount``.

The first three tests already pass. The last three describe behaviour the
function is *supposed* to have but currently does not — they fail today and
document the bug filed in ISSUE.md.
"""

import pytest

from src.wallet import parse_amount


# --- already-passing baseline -------------------------------------------------

def test_parses_plain_dollars():
    assert parse_amount("$5.00") == 500


def test_parses_thousands_separator():
    assert parse_amount("$1,234.50") == 123450


def test_parses_without_dollar_sign():
    assert parse_amount("12.00") == 1200


# --- currently failing: the bug to fix ---------------------------------------

def test_no_float_rounding_error():
    # 0.29 * 100 in float is 28.999... which int() truncates to 28.
    assert parse_amount("$0.29") == 29


def test_rejects_negative_amounts():
    with pytest.raises(ValueError):
        parse_amount("-$5.00")


def test_rejects_non_numeric_input():
    with pytest.raises(ValueError, match="not a valid amount"):
        parse_amount("free money")
