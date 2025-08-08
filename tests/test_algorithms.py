import unittest

from titancode.algorithms import (
    merge_sort,
    quick_sort,
    heap_sort,
    binary_search,
    bfs,
    dfs,
    dijkstra,
    topological_sort,
    kmp_search,
    rabin_karp_search,
    knapsack_01,
    edit_distance,
    gcd,
    lcm,
    sieve_primes,
    fast_power,
)


class TestSortingSearching(unittest.TestCase):
    def test_sorting(self):
        data = [5, 1, 4, 2, 8, 0, -3]
        expected = sorted(data)
        self.assertEqual(merge_sort(data), expected)
        self.assertEqual(quick_sort(data), expected)
        self.assertEqual(heap_sort(data), expected)

    def test_binary_search(self):
        arr = [1, 3, 5, 7, 9]
        self.assertEqual(binary_search(arr, 5), 2)
        self.assertEqual(binary_search(arr, 2), -1)


class TestGraph(unittest.TestCase):
    def test_bfs_dfs(self):
        g = {
            "A": [("B", 1), ("C", 1)],
            "B": [("D", 1)],
            "C": [("D", 1)],
            "D": [],
        }
        b = bfs(g, "A")
        d = dfs(g, "A")
        self.assertEqual(b[0], "A")
        self.assertEqual(d[0], "A")
        self.assertIn("D", b)
        self.assertIn("D", d)

    def test_dijkstra(self):
        g = {
            "A": [("B", 1.0), ("C", 4.0)],
            "B": [("C", 2.0), ("D", 5.0)],
            "C": [("D", 1.0)],
            "D": [],
        }
        dist = dijkstra(g, "A")
        self.assertAlmostEqual(dist["D"], 4.0)

    def test_topo(self):
        dag = {
            "A": ["B", "C"],
            "B": ["D"],
            "C": ["D"],
            "D": [],
        }
        order = topological_sort(dag)
        self.assertEqual(set(order), {"A", "B", "C", "D"})
        self.assertLess(order.index("A"), order.index("D"))


class TestStringsDPMath(unittest.TestCase):
    def test_strings(self):
        text = "ababcabcabababd"
        pattern = "ababd"
        self.assertEqual(kmp_search(text, pattern), [10])
        self.assertEqual(rabin_karp_search(text, pattern), [10])

    def test_dp(self):
        weights = [2, 3, 4, 5]
        values = [3, 4, 5, 6]
        capacity = 5
        self.assertEqual(knapsack_01(weights, values, capacity), 7)
        self.assertEqual(edit_distance("kitten", "sitting"), 3)

    def test_math_utils(self):
        self.assertEqual(gcd(48, 18), 6)
        self.assertEqual(lcm(4, 6), 12)
        self.assertEqual(sieve_primes(10), [2, 3, 5, 7])
        self.assertEqual(fast_power(2, 10), 1024)
        self.assertEqual(fast_power(2, 10, 1000), 24)


if __name__ == "__main__":
    unittest.main()