"""Print an original inspired-by Mahogany Teakwood DIY candle recipe."""

ENTRY = (
    "Mahogany Teakwood, inspired-by: original blend from public notes only. "
    "One 220 ml jar, 8 cm wide.\n"
    "Weigh 200 g soy-coconut wax (GW464-type) and 16 g fragrance (8% load): "
    "rich mahogany 6 g, black teakwood 5 g, dark oak 3 g, frosted lavender 2 g "
    "— woods first, lavender a cool edge. Wick: one tabbed CD-16 cotton wick, "
    "15 cm (~1 g), stuck dead-centre.\n"
    "Melt in a double boiler to 80°C, never direct heat. Off heat at 65°C add "
    "all 16 g fragrance; stir gently 2 minutes so it binds, not pools. Warm "
    "the jar, dry it, pour slowly at 57°C; tap out bubbles, pin the wick "
    "centred. 216 g total fills to the shoulder; keep 10 g back to top up any "
    "sinkhole by the wick after 1 hour.\n"
    "Cool 24 h untouched, lid on; cure 12 days before burning (soy needs it "
    "for throw). Trim wick to 5 mm; first burn 2-3 hours until the melt pool "
    "reaches the glass, to stop tunnelling.\n"
    "Safety: burn on a heatproof surface, max 4 hours, never unattended; stop "
    "at 1 cm of wax left so the jar cannot overheat and crack."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as entry:
            entry.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
