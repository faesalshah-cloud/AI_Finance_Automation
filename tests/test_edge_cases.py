import unittest
from invoice import extract
class EdgeTests(unittest.TestCase):
    def test_invalid_amounts(self):
        for amount in ['NaN','Infinity','-100']:
            self.assertFalse(extract(f'Taxable: {amount}\nGST: 0\nTotal: {amount}')['arithmetic_valid'])
    def test_rounding(self):
        self.assertTrue(extract('Taxable: 100.10\nGST: 18.02\nTotal: 118.12')['arithmetic_valid'])
