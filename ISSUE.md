# Bug: `parse_amount` mishandles cents, negatives, and junk input

`src/wallet.py::parse_amount` converts a dollar string to integer cents, but it
has three defects:

1. **Float rounding.** `parse_amount("$0.29")` returns `28` instead of `29`
   because `0.29 * 100` is `28.999...` in floating point and `int()` truncates.
2. **No negative-amount guard.** `parse_amount("-$5.00")` returns `-500`
   silently; negative charges should raise `ValueError`.
3. **Unclear validation error.** `parse_amount("free money")` raises an opaque
   `ValueError` from `float()` ("could not convert string to float"); invalid
   input should raise `ValueError` with a clear message ("... is not a valid
   amount").

### Expected behaviour
- Parse cents exactly (no float drift) — use integer/`Decimal` math.
- Raise `ValueError` on negative amounts.
- Raise `ValueError` with a clear message on non-numeric input.

`tests/test_wallet.py` already encodes the desired behaviour; the last three
tests fail today.

### Acceptance
`pytest` is green and the public signature of `parse_amount` is unchanged.
