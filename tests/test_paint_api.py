import unittest

from paint_calculator.api import calculate_feet, calculate_gallons_required


class PaintApiUnitTests(unittest.TestCase):
    def test_calculate_feet_uses_wall_area(self):
        # Room: 10 x 10 x 10
        # Expected wall area = ((10*2) + (10*2)) * 10 = 400
        result = calculate_feet({"length": 10, "width": 10, "height": 10})
        self.assertEqual(result, 400)

    def test_calculate_gallons_rounds_up_and_uses_400_sqft(self):
        # 401 sq ft should need 2 gallons (400 sq ft per gallon, rounded up)
        result = calculate_gallons_required({"ft": 401})
        self.assertEqual(result, 2)


if __name__ == "__main__":
    unittest.main()
