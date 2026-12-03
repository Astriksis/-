import unittest
import main_before
import main


class TestOptimization(unittest.TestCase):
    def test_statistics(self):
        numbers = [2, 4, 6, 8]
        old_result = main_before.calculate_statistics(numbers)
        new_result = main.calculate_statistics(numbers)
        for key in old_result:
            self.assertAlmostEqual(
                old_result[key],
                new_result[key]
            )

    def test_frequencies(self):
        numbers = [1, 2, 2, 3, 3, 3]
        old_result = main_before.count_frequencies(numbers)
        new_result = main.count_frequencies(numbers)
        self.assertEqual(dict(old_result), dict(new_result))

    def test_empty_statistics(self):
        with self.assertRaises(ValueError):
            main.calculate_statistics([])

    def test_empty_frequencies(self):
        with self.assertRaises(ValueError):
            main.count_frequencies([])

    def test_custom_data(self):
        numbers = [10, 10, 20, 30, 30]

        old_stats = main_before.calculate_statistics(numbers)
        new_stats = main.calculate_statistics(numbers)
        
        for key in old_stats:
            self.assertAlmostEqual(
                old_stats[key],
                new_stats[key],
                msg=f"Несовпадение в статистике для ключа '{key}'"
            )

        old_freq = main_before.count_frequencies(numbers)
        new_freq = main.count_frequencies(numbers)
        
        self.assertEqual(
            dict(old_freq),
            dict(new_freq),
            msg="Несовпадение в подсчете частот"
        )
        
        self.assertEqual(new_stats['average'], 20.0)
        self.assertEqual(new_stats['minimum'], 10)
        self.assertEqual(new_stats['maximum'], 30)
        self.assertEqual(new_freq[10], 2)
        self.assertEqual(new_freq[20], 1)
        self.assertEqual(new_freq[30], 2)


if __name__ == "__main__":
    unittest.main()