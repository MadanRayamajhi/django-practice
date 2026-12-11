from django.test import SimpleTestCase


def calculate_total(price, quantity):
    return price * quantity


class CalculateTotalTests(SimpleTestCase):
    def test_calculates_total(self):
        self.assertEqual(calculate_total(100, 3), 300)

    def test_zero_quantity(self):
        self.assertEqual(calculate_total(100, 0), 0)

    def test_decimal_values(self):
        self.assertEqual(calculate_total(10.5, 2), 21.0)