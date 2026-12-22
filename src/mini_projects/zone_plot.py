"""Draw concentric distance zones around a point.

The sample zones are a simplified illustration of how radiation exposure falls with distance.
They are not measurements and must not be used for safety decisions.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass

from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.patches import Circle


@dataclass(frozen=True)
class Zone:
    radius_m: float
    colour: str
    label: str


SAMPLE_ZONES = [
    Zone(10, "darkred", "0-10 m: extreme"),
    Zone(100, "red", "10-100 m: very high"),
    Zone(1000, "orange", "100 m-1 km: high"),
    Zone(3000, "gold", "1-3 km: moderate"),
]


def draw(ax: Axes, zones: list[Zone], title: str) -> None:
    """Draw the zones on the given axes, largest first so that small ones stay visible."""
    if not zones:
        raise ValueError("at least one zone is needed")
    ordered = sorted(zones, key=lambda z: z.radius_m, reverse=True)
    # The radii span several orders of magnitude, so space the rings evenly.
    for position, zone in enumerate(ordered):
        ax.add_patch(Circle((0, 0), len(ordered) - position, color=zone.colour, label=zone.label))
    ax.plot(0, 0, "k*", markersize=12, label="Source")
    limit = len(ordered) + 0.3
    ax.set(xlim=(-limit, limit), ylim=(-limit, limit), aspect="equal", title=title)
    ax.axis("off")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 0), ncols=2, frameon=False)


def main() -> None:
    parser = argparse.ArgumentParser(description="Draw concentric distance zones.")
    parser.add_argument("-o", "--output", default="zones.png", help="image file to write")
    output = parser.parse_args().output
    figure = Figure(figsize=(7, 7.5), layout="constrained")
    draw(figure.subplots(), SAMPLE_ZONES, "Exposure zones (illustrative, not to scale)")
    figure.savefig(output, dpi=150)
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
