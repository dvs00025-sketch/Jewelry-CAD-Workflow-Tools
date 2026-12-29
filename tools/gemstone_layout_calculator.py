#!/usr/bin/env python3
"""Estimate round-stone count for straight or circular layouts."""
from __future__ import annotations

import argparse
import math

def straight_count(length_mm: float, stone_diameter_mm: float,
                   gap_mm: float = 0.0) -> int:
    """Maximum count in a straight row, including no gap after final stone."""
    _validate(length_mm, stone_diameter_mm, gap_mm)
    pitch = stone_diameter_mm + gap_mm
    return max(0, math.floor((length_mm + gap_mm) / pitch + 1e-12))

def circular_count(diameter_mm: float, stone_diameter_mm: float,
                   gap_mm: float = 0.0) -> int:
    """Estimate stones around a circle using circumference divided by pitch."""
    _validate(diameter_mm, stone_diameter_mm, gap_mm)
    circumference = math.pi * diameter_mm
    pitch = stone_diameter_mm + gap_mm
    return max(0, math.floor(circumference / pitch + 1e-12))

def _validate(length: float, stone: float, gap: float) -> None:
    if length <= 0 or stone <= 0:
        raise ValueError("Layout dimension and stone diameter must be greater than zero.")
    if gap < 0:
        raise ValueError("Gap cannot be negative.")

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--length", type=float, help="Available straight-row length in mm")
    group.add_argument("--circle-diameter", type=float, help="Layout circle diameter in mm")
    parser.add_argument("--stone-diameter", type=float, required=True, help="Stone diameter in mm")
    parser.add_argument("--gap", type=float, default=0.0, help="Clear gap between stones in mm (default: 0)")
    args = parser.parse_args()
    try:
        if args.length is not None:
            count = straight_count(args.length, args.stone_diameter, args.gap)
            print(f"Estimated straight-row count: {count}")
        else:
            count = circular_count(args.circle_diameter, args.stone_diameter, args.gap)
            print(f"Estimated circular-layout count: {count}")
        print(f"Stone pitch: {args.stone_diameter + args.gap:.3f} mm")
        print("Note: simplified geometric estimate; check actual seats, prongs and edge clearances.")
    except ValueError as exc:
        parser.error(str(exc))

if __name__ == "__main__":
    main()
