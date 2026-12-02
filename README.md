# harbourfare

Fare rules for the Harbour Ferry crossings, plus the public fare table page.

    pip install -r requirements-dev.txt -e .
    pytest
    python scripts/build_site.py site

## Rules

- Each crossing has an adult off-peak fare (`ROUTES`).
- Peak sailings cost 20% more. Child, student and other discounts come off
  that (`PASSENGER_DISCOUNTS`). Bikes are a flat $1.00 on top.
- Cash fares are rounded to the nearest 5 cents.

## Wanted

- **Senior fare (#12):** council approved 40% off for riders 65+ from
  January 1. Needs a test first, then the rule, then the fare table page
  updated.
- **CI (#9):** nothing runs the tests yet. We support Python 3.11 to 3.13
  and the fare page should only go live when the tests pass.
- **Releases (#10):** the ticket machines install the package from a
  release file, so each release needs the wheel attached.
