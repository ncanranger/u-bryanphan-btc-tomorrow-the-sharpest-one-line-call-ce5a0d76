# DOSSIER — BTC Tomorrow: The Sharpest One-Line Call

Entry: "BTC/USD closes Dec 12 (UTC) at $45,812: the $46,400 weekly
floor breaks while spot ETFs are shut Saturday."
(106 characters, 106 bytes, one sentence)

## Market snapshot at build time (11 Dec 2026, ~12:00 WIB / 05:00 UTC)

- BTC $46,770 (CoinGecko), -4.1% in 24h; Dec 10 close $46,884, -7.05%.
- Fed hiked 25bp on Dec 9 to 4.00–4.25%; median dot 4.6% end-2027.
- November CPI printed 3.7% on Dec 10; January hike odds briefly ~80%.
- Spot BTC ETFs took in $809M Mon–Wed, then -$86M on Dec 10.
- Fear & Greed at 5 (extreme fear).
- $46,400 is the weekly-close floor: below it, a tenth straight
  losing week is confirmed.

## Why this call

One catalyst only: Saturday removes the spot-ETF bid — the buyer that
absorbed $809M earlier in the week — on exactly the day the $46,400
weekly floor is tested. The close is exact ($45,812, about 1.3% below
the floor: a break, not a collapse), dated (Dec 12 UTC), and the
direction is unambiguous. No hedge, no second catalyst, no filler.

## Program

`main.py` is stdlib-only and deterministic. It writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
byte-exact with no trailing newline, reads it back, and verifies the
sha256 before exiting 0. No network, no inputs, no randomness.
