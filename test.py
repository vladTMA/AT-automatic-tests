# test.py

import unittest
from main import *

class TestDivide(unittest.TestCase):
    def test_divide_success(self):
        self.assertEqual(reminder(5, 5), 0)
        self.assertEqual(reminder(0, -9), 0)
        self.assertEqual(reminder(7, 3), 1)
        self.assertEqual(reminder(9, -7), -5)
        self.assertAlmostEqual(reminder(1.2, 1.1), 0.1, places=7)
        self.assertAlmostEqual(reminder(1.01, 1.11), 0.1, delta=1e-9)

    def test_divide_by_zero(self):
        self.assertRaises(ValueError, reminder, 8, 0)
        self.assertRaises(ValueError, reminder, -1, 0)

    def test_negative_values(self):
        # отрицательные делимые
        self.assertEqual(reminder(-7, 3), -1)
        self.assertEqual(reminder(-7, -3), -1)
        self.assertEqual(reminder(7, -3), 1)

        # когда делимое кратно делителю
        self.assertEqual(reminder(-9, 3), 0)
        self.assertEqual(reminder(9, -3), 0)

    def test_large_numbers(self):
        # большие положительные числа
        self.assertEqual(reminder(10 ** 12, 10 ** 6), 0)
        self.assertEqual(reminder(10 ** 12 + 12345, 10 ** 6), 12345)

        # большие отрицательные числа
        self.assertEqual(reminder(-10 ** 12 - 54321, 10 ** 6), -945679)
        self.assertEqual(reminder(10 ** 12 + 54321, -10 ** 6), 54321)

        # смешанные большие числа
        self.assertEqual(reminder(999999999999, 97), 999999999999 % 97)


if __name__ == '__main__':
    unittest.main()





