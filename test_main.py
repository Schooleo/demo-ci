import unittest
from main import calculate_sum_and_average, get_numbers_from_user, calculate_sum_two

class TestCalculateFunctions(unittest.TestCase):

    def test_valid_numbers(self):
        self.assertEqual(calculate_sum_and_average([1, 2, 3]), (6, 2.0))

    def test_empty_list(self):
        with self.assertRaises(ValueError) as context:
            calculate_sum_and_average([])
        self.assertEqual(str(context.exception), "Dãy số không được rỗng nha.")

    def test_negative_numbers(self):
        with self.assertRaises(ValueError):
            calculate_sum_and_average([1, -2, 3])

    def test_non_numeric_input(self):
        with self.assertRaises(ValueError):
            calculate_sum_and_average(["a", "b", "c"])

    def test_calcTwoSum_returnsEqual(self):
        self.assertEqual(calculate_sum_two(1, 2), 3)
        self.assertEqual(calculate_sum_two(-1, 1), 0)
    
    def test_calcTwoSum_assertError(self):
        with self.assertRaises(ValueError):
            calculate_sum_two("a", "b")

if __name__ == '__main__':
    unittest.main()
