#!/usr/bin/env python3
"""Convert ring inner diameter/circumference to an approximate US ring size.

The US-size conversion is an approximation based on the common relationship:
US size ~= 3 * inner diameter (mm) - 小
The empirical formula below is calibrated to common half-size increments.
Always confirm with the sizing standard used by your workshop.
"""
from __future__ import annotations

import argparse
import math

# Approximate US sizes and corresponding inner diameters in millimetres.
# Values are rounded reference values; use the exact chart required by your market.
US_DIAMETERS_MM = [
    (3.0, 14.05), (3.5, 14.45), (4.0, 14.86), (4.5, 15.27),
    (5.0, 15.70), (5.5, 16.10), (6.0, 16.51), (6.5, 16.92),
    (7.0, 17.35), (7.5, 17.75), (8.0, 18.19), (8.5, 18.59),
    (9.0, 18.89), (9.5, 19.41), (10.0, 19.84), (10.5, 20.20),
    (11.0, 20.68), (11.5, 21.08), (12.0, 21.49), (12.5, 21.89),
    (13.0, 22.33), (13.5, 22.60), (14.0, 23.01),
]

def nearest_us_size(diameter_mm: float) -> tuple[float, float]:
    """Return nearest chart size and its chart diameter."""
    if diameter_mm <= 0:
        raise ValueError("Diameter must be greater than zero.")
    return min(US_DIAMETERS_MM, key=lambda item: abs(item[1] - diameter_mm))

def convert(diameter_mm: float | None = None,
            circumference_mm: float | None = None) -> dict[str, float]:
    """Return inner diameter, circumference and nearest chart size."""
    if (diameter_mm is None) == (circumference_mm is None):
        raise ValueError("Provide exactly one of diameter or circumference.")
    diameter = diameter_mm if diameter_mm is not None else circumference_mm / math.pi
    if diameter <= 0:
        raise ValueError("Measurement must be greater than zero.")
    size, chart_diameter = nearest_us_size(diameter)
    return {
        "diameter_mm": diameter,
        "circumference_mm": math.pi * diameter,
        "nearest_us_size": size,
        "chart_diameter_mm": chart_diameter,
    }

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--diameter", type=float, help="Inner diameter in millimetres")
    group.add_argument("--circumference", type=float, help="Inner circumference in millimetres")
    args = parser.parse_args()
    try:
        result = convert(args.diameter, args.circumference)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Inner diameter:       {result['diameter_mm']:.2f} mm")
    print(f"Inner circumference:  {result['circumference_mm']:.2f} mm")
    print(f"Nearest US size:      {result['nearest_us_size']:g}")
    print(f"Chart diameter:       {result['chart_diameter_mm']:.2f} mm")

if __name__ == "__main__":
    main()
