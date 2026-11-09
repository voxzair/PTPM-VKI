import unittest

from src.delivery import calculate_delivery_cost


class TestDeliveryCalculation(unittest.TestCase):

    def test_calculates_cost_for_regular_package(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 100, "обычный"),
            (700, "2026-09-04"),
        )

    def test_accepts_minimum_allowed_weight(self):
        self.assertEqual(
            calculate_delivery_cost(0.1, 1, "обычный"),
            (205, "2026-09-04"),
        )

    def test_accepts_maximum_allowed_weight(self):
        self.assertEqual(
            calculate_delivery_cost(50.0, 1, "обычный"),
            (307, "2026-09-04"),
        )
        
    def test_rejects_weight_below_minimum(self):
        self.assertEqual(
            calculate_delivery_cost(0.09, 100, "обычный"),
            (-1, "0000-00-00"),
        )

    def test_rejects_weight_above_maximum(self):
        self.assertEqual(
            calculate_delivery_cost(50.1, 100, "обычный"),
            (-1, "0000-00-00"),
        )

    def test_accepts_minimum_allowed_distance(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 1, "обычный"),
            (205, "2026-09-04"),
        )

    def test_rejects_zero_distance(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 0, "обычный"),
            (-1, "0000-00-00"),
        )

    def test_accepts_maximum_allowed_distance(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 5000, "обычный"),
            (25200, "2026-09-13"),
        )

    def test_rejects_distance_above_maximum(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 5001, "обычный"),
            (-1, "0000-00-00"),
        )

    def test_rejects_unknown_package_type(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 100, "экзотический"),
            (-1, "0000-00-00"),
        )

    def test_adds_fragile_package_surcharge(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 100, "хрупкий"),
            (1000, "2026-09-04"),
        )

    def test_adds_dangerous_package_surcharge(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 100, "опасный"),
            (1700, "2026-09-04"),
        )

    def test_does_not_apply_weight_multiplier_at_five_kilograms(self):
        self.assertEqual(
            calculate_delivery_cost(5.0, 100, "обычный"),
            (700, "2026-09-04"),
        )

    def test_applies_weight_multiplier_above_five_kilograms(self):
        self.assertEqual(
            calculate_delivery_cost(5.1, 100, "обычный"),
            (840, "2026-09-04"),
        )

    def test_applies_weight_multiplier_below_twenty_kilograms(self):
        self.assertEqual(
            calculate_delivery_cost(19.9, 100, "обычный"),
            (840, "2026-09-04"),
        )

    def test_applies_higher_weight_multiplier_at_twenty_kilograms(self):
        self.assertEqual(
            calculate_delivery_cost(20.0, 100, "обычный"),
            (1050, "2026-09-04"),
        )

    def test_doubles_cost_for_express_delivery(self):
        cost, _ = calculate_delivery_cost(
            1.0, 100, "обычный", is_express=True
        )
        self.assertEqual(cost, 1400)

    def test_express_delivery_takes_at_least_one_day(self):
        _, delivery_date = calculate_delivery_cost(
            1.0, 100, "обычный", is_express=True
        )
        self.assertEqual(delivery_date, "2026-09-04")

    def test_calculates_one_day_for_five_hundred_kilometers(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 500, "обычный"),
            (2700, "2026-09-04"),
        )

    def test_calculates_two_days_for_one_thousand_kilometers(self):
        self.assertEqual(
            calculate_delivery_cost(1.0, 1000, "обычный"),
            (5200, "2026-09-05"),
        )


if __name__ == "__main__":
    unittest.main()
