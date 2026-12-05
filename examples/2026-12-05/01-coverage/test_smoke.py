import unittest
from discount import discounted_total
class DiscountTest(unittest.TestCase):
    def test_type(self):
        self.assertIsInstance(discounted_total(120), int)
