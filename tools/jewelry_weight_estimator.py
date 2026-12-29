#!/usr/bin/env python3
"""Estimate jewelry metal weight from CAD volume and alloy density."""
from __future__ import annotations

import argparse

# Approximate density examples in g/cm^3. Confirm the exact alloy with your supplier.
DENSITY_G_CM3 = {
    "silver": 10.49,
    "gold_14k_yellow": 13.1,
    "gold_18k_yellow": 15.5,
    "gold_18k_white": 15.6,
    "platinum_950": 21.45,
}

def estimate_weight(volume: float, density_g_cm3: float,
                    unit: str = "mm3", allowance_percent: float = 0.0) -> dict[str, float]:
    """Return theoretical and allowance-adjusted grams.

    volume may be supplied in mm3 or cm3. Allowance is a simple multiplier,
    not a casting yield or process simulation.
    """
    if volume <= 0 or density_g_cm3 <= 0:
        raise ValueError("Volume and density must be greater than zero.")
    if allowance_percent < 0:
        raise ValueError("Allowance cannot be negative.")
    if unit == "mm3":
        volume_cm3 = volume / 1000.0
    elif unit == "cm3":
        volume_cm3 = volume
    else:
        raise ValueError("Unit must be 'mm3' or 'cm3'.")
    theoretical = volume_cm3 * density_g_cm3
    adjusted = theoretical * (1 + allowance_percent / 100)
    return {"volume_cm3": volume_cm3, "theoretical_g": theoretical,
            "with_allowance_g": adjusted}

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--volume", type=float, required=True, help="CAD volume")
    parser.add_argument("--unit", choices=("mm3", "cm3"), default="mm3")
    parser.add_argument("--density", type=float, help="Density in g/cm^3")
    parser.add_argument("--material", choices=tuple(DENSITY_G_CM3),
                        help="Built-in approximate alloy density")
    parser.add_argument("--allowance", type=float, default=0.0,
                        help="Optional percentage added to theoretical weight")
    args = parser.parse_args()
    if (args.density is None) == (args.material is None):
        parser.error("Provide exactly one of --density or --material.")
    density = args.density if args.density is not None else DENSITY_G_CM3[args.material]
    try:
        result = estimate_weight(args.volume, density, args.unit, args.allowance)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Volume:                 {result['volume_cm3']:.4f} cm^3")
    print(f"Theoretical metal mass: {result['theoretical_g']:.3f} g")
    print(f"With allowance:         {result['with_allowance_g']:.3f} g")
    print("Estimate only: verify alloy density and CAD volume before quoting or casting.")

if __name__ == "__main__":
    main()
