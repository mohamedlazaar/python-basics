import math_functions
import unittest

class TestCalc(unittest.TestCase):
    def test_add(self):
        result = math_functions.add(10,5)
        self.assertEqual(result,  15)
    def test_substract(self):
        result = math_functions.subtract(10, 5)
        self.assertEqual(result, 5)
    def test_division(self):
        result = math_functions.divide(10, 5)
        self.assertEqual(result, 2)
        # with self.assertRaises(ValueError):
        #     result = math_functions.divide(10, 0)
        
if __name__ == '__main__':
    unittest.main()