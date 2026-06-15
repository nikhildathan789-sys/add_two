import unittest
from math import inf

def add(a, b):
    return a + b

class TestAddition(unittest.TestCase):

    def test_positive_numbers(self):
        self.assertEqual(add(1, 2), 3)
        self.assertEqual(add(10, 20), 30)

    def test_negative_numbers(self):
        self.assertEqual(add(-1, -2), -3)
        self.assertEqual(add(-10, -20), -30)

    def test_mixed_numbers(self):
        self.assertEqual(add(-1, 2), 1)
        self.assertEqual(add(10, -20), -10)

    def test_zero(self):
        self.assertEqual(add(0, 0), 0)
        self.assertEqual(add(0, 5), 5)
        self.assertEqual(add(-5, 0), -5)

    def test_inf_and_nan(self):
        with self.assertRaises(TypeError):
            add(inf, 2)
        with self.assertRaises(TypeError):
            add(-inf, 2)
        with self.assertRaises(TypeError):
            add(1, nan)

def nan():
    return float('nan')

if __name__ == '__main__':
    unittest.main()