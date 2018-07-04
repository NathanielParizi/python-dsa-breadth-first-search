import unittest

from solution import breadth_first


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        self.assertEqual(breadth_first([[1, 2], [3], [3], [0]], 0), [0, 1, 2, 3])

    def test_case_2(self):
        self.assertEqual(breadth_first([[], [1]], 1), [1])


if __name__ == "__main__":
    unittest.main()
