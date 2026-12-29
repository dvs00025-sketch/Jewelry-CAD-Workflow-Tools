# Jewelry CAD Workflow Tools

A practical, open-source collection of utilities for jewelry CAD designers, modelers, and makers.

This project focuses on repetitive calculations in everyday jewelry workflows: ring sizing, gemstone layouts, metal-weight estimates, and production preparation.

## Tools

| Tool | Purpose |
| --- | --- |
| [Ring size converter](tools/ring_size_converter.py) | Convert inner diameter or circumference to an approximate US ring size. |
| [Gemstone layout calculator](tools/gemstone_layout_calculator.py) | Estimate round-stone counts for straight rows and circular layouts. |
| [Jewelry weight estimator](tools/jewelry_weight_estimator.py) | Estimate theoretical metal mass from CAD volume and alloy density. |

## Quick start

Requires Python 3.9 or later. The tools use only the Python standard library.

```bash
git clone https://github.com/dvs00025-sketch/Jewelry-CAD-Workflow-Tools.git
cd Jewelry-CAD-Workflow-Tools

python tools/ring_size_converter.py --diameter 17.35
python tools/gemstone_layout_calculator.py --length 30 --stone-diameter 2 --gap 0.15
python tools/jewelry_weight_estimator.py --volume 850 --density 15.5 --unit mm3

python -m unittest discover -s tests -v
```

Run any tool with `--help` to see all available options.

## Example commands

**Ring sizing**
```bash
python tools/ring_size_converter.py --diameter 17.35
python tools/ring_size_converter.py --circumference 54.5
```

**Stone layout**
```bash
python tools/gemstone_layout_calculator.py --length 30 --stone-diameter 2 --gap 0.15
python tools/gemstone_layout_calculator.py --circle-diameter 12 --stone-diameter 1.5 --gap 0.1
```

**Metal weight**
```bash
python tools/jewelry_weight_estimator.py --volume 850 --material gold_18k_yellow
python tools/jewelry_weight_estimator.py --volume 0.85 --unit cm3 --density 15.5 --allowance 5
```

Built-in density presets are approximate examples for silver, selected gold alloys, and platinum. For production or quotations, use the density supplied for the exact alloy by your workshop or refiner.

## Project structure

```
tools/
  ring_size_converter.py
  gemstone_layout_calculator.py
  jewelry_weight_estimator.py
tests/
  test_calculators.py
docs/
  workflow-notes.md
LICENSE
.gitignore
```

## Accuracy and manufacturing notes

These utilities provide planning estimates, not manufacturing guarantees.

- **Ring sizes:** sizing standards and conversion charts vary by region and supplier. Confirm the sizing system required by your customer or workshop.
- **Gemstone layouts:** calculations use idealized geometry. Real settings need allowances for girdles, prongs, seats, tooling, and finishing.
- **Metal weights:** estimates depend on accurate CAD volume and actual alloy density. Porosity, sprues, supports, casting yield, and polishing losses are not automatically modeled.

Always verify dimensions and weights in your CAD software and with your production workshop before manufacturing.

## Roadmap

- Matrix/Rhino workflow helpers
- Curved and radial gemstone-layout calculators
- Additional ring-size standards with clearly documented reference charts
- CAD export validation and production checklists

## Contributing

Issues and pull requests are welcome. Please include units, assumptions, and a reproducible example with new calculators.

## License

Released under the MIT License. See [LICENSE](LICENSE).
