"""Rate how complex a business request is, from 1 to 5, with simple rules."""

from __future__ import annotations

import argparse
import re

# Each phrase adds its weight once, however often it appears.
WEIGHTS = {
    "strategic plan": 2,
    "strategy": 2,
    "roadmap": 2,
    "transformation": 1,
    "trade-offs": 1,
    "budget": 1,
    "cost": 1,
    "roi": 1,
    "risk": 1,
    "industry trends": 1,
    "stakeholders": 1,
}


def matched_phrases(query: str) -> list[str]:
    """Return the known phrases that appear in the query as whole words."""
    text = " ".join(query.lower().split())
    return [p for p in WEIGHTS if re.search(rf"(?<!\w){re.escape(p)}(?!\w)", text)]


def rate(query: str) -> int:
    """Return a rating from 1 (simple) to 5 (complex)."""
    return max(1, min(5, sum(WEIGHTS[p] for p in matched_phrases(query))))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("query", help="the request to rate, in quotes")
    query = parser.parse_args().query
    print(f"Complexity: {rate(query)}/5")
    print("Matched: " + (", ".join(matched_phrases(query)) or "nothing"))


if __name__ == "__main__":
    main()
