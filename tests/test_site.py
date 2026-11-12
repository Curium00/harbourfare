import runpy
from pathlib import Path

from harbourfare import PASSENGER_DISCOUNTS

ROOT = Path(__file__).resolve().parent.parent


def test_site_has_a_column_for_every_passenger_type(tmp_path):
    build = runpy.run_path(str(ROOT / "scripts" / "build_site.py"))["build"]
    page = build(tmp_path).read_text(encoding="utf-8")
    for passenger in PASSENGER_DISCOUNTS:
        assert f"<th>{passenger.title()}</th>" in page
