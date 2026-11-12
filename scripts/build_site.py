"""Builds the public fare table as a static web page.

Usage: python scripts/build_site.py <output-folder>
"""

import html
import os
import sys
from pathlib import Path

import harbourfare
from harbourfare import PASSENGER_DISCOUNTS, ROUTES, format_cents, quote


def build(out_dir: Path) -> Path:
    passengers = list(PASSENGER_DISCOUNTS)
    head = "".join(f"<th>{html.escape(p.title())}</th>" for p in passengers)
    rows = []
    for route in ROUTES:
        for peak in (False, True):
            cells = "".join(f"<td>{format_cents(quote(route, p, peak=peak))}</td>" for p in passengers)
            label = "Peak" if peak else "Off-peak"
            rows.append(f"<tr><th scope=\"row\">{html.escape(route)}</th><td>{label}</td>{cells}</tr>")

    commit = os.environ.get("GITHUB_SHA", "local")[:7]
    page = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Harbour Ferry fares</title>
<style>
body{{font:16px/1.5 system-ui,sans-serif;margin:0;background:#f3f6f8;color:#14202b}}
header{{background:#0b4f6c;color:#fff;padding:28px 6vw}}
h1{{margin:0;font-size:34px}}
main{{padding:24px 6vw;overflow-x:auto}}
table{{border-collapse:collapse;background:#fff;min-width:640px}}
th,td{{padding:8px 14px;border-bottom:1px solid #d5dde3;text-align:right}}
th[scope=row],td:nth-child(2){{text-align:left}}
thead th{{background:#e3edf2}}
footer{{padding:0 6vw 24px;color:#566573;font-size:14px}}
</style></head><body>
<header><h1>Harbour Ferry fares</h1><p>Cash fares, rounded to the nearest 5 cents. Bikes {format_cents(harbourfare.BIKE_FEE)} extra.</p></header>
<main><table>
<thead><tr><th scope="col">Crossing</th><th scope="col">Time</th>{head}</tr></thead>
<tbody>
{chr(10).join(rows)}
</tbody></table></main>
<footer>harbourfare {harbourfare.__version__} &middot; built from commit {commit}</footer>
</body></html>
"""
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "index.html"
    target.write_text(page, encoding="utf-8")
    return target


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: python scripts/build_site.py <output-folder>")
    print(f"Wrote {build(Path(sys.argv[1]))}")
