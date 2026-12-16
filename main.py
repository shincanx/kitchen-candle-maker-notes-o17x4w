import os

TEXT = """Maker Notes: Mahogany-Teakwood Kitchen Candle (inspired-by, my own blend)

Third test pour — extra lavender turned soapy before. One 70mm-wide, 80mm-tall jar, filled 12mm below rim. Wick: tabbed CD-12 cotton, 3g, glued centre.

Weigh 190g coconut-soy wax + 17g fragrance (8.9% load): rich mahogany 6g, black teakwood 5g, dark oak 4g, frosted lavender 2g. Total pour 207g; woods lead, lavender frosts top.

1. Melt wax in a double boiler to 82°C.
2. Off heat at 74°C, add fragrance and stir 2 minutes, scraping the jug; hotter flashes lavender, cooler beads oil.
3. Warm jar, cool wax to 60°C, pour slow and thin. Centre wick with clothespin on rim; tap jar twice for bubbles.
4. Cool 24h undisturbed, no drafts. Sinkhole by wick? Heat-gun surface flat, let reset.

Cure lidded 10 days. First burn 2-3h till melt pool nears glass; trim wick to 5mm before relighting.

Safety: burn on a heatproof tray away from curtains and never leave it unattended."""

out = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
