import unittest
from discount import discounted_total
class DiscountTest(unittest.TestCase):
    def test_discount(self):
        self.assertEqual(discounted_total(120), 110)
