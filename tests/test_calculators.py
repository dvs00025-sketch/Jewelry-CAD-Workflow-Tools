import unittest

from tools.gemstone_layout_calculator import circular_count, straight_count
from tools.jewelry_weight_estimator import estimate_weight
from tools.ring_size_converter import convert

class CalculatorTests(unittest.TestCase):
    def test_ring_diameter_conversion(self):
        result = convert(diameter_mm=17.35)
        self.assertEqual(result["nearest_us_size"], 7.0)
        self.assertAlmostEqual(result["circumference_mm"], 17.35 * 3.141592653589793)

    def test_ring_circumference_conversion(self):
        result = convert(circumference_mm=17.35 * 3.141592653589793)
        self.assertEqual(result["nearest_us_size"], 7.0)

    def test_straight_stone_count(self):
        self.assertEqual(straight_count(10, 2, 0), 5)
        self.assertEqual(straight_count(10, 2, 0.5), 4)

    def test_circular_stone_count(self):
        self.assertEqual(circular_count(10, 2, 0), 15)

    def test_weight_mm3(self):
        result = estimate_weight(1000, 10, "mm3", 5)
        self.assertAlmostEqual(result["theoretical_g"], 10)
        self.assertAlmostEqual(result["with_allowance_g"], 10.5)

if __name__ == "__main__":
    unittest.main()
