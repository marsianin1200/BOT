import unittest

from titancode.datastructures import Stack, Queue, MinHeap, DisjointSet, Trie


class TestStackQueue(unittest.TestCase):
    def test_stack(self):
        s = Stack[int]()
        s.push(1)
        s.push(2)
        self.assertEqual(s.peek(), 2)
        self.assertEqual(s.pop(), 2)
        self.assertEqual(s.pop(), 1)
        self.assertTrue(s.is_empty())
        with self.assertRaises(IndexError):
            s.pop()

    def test_queue(self):
        q = Queue[int]()
        q.enqueue(1)
        q.enqueue(2)
        self.assertEqual(q.peek(), 1)
        self.assertEqual(q.dequeue(), 1)
        self.assertEqual(q.dequeue(), 2)
        self.assertTrue(q.is_empty())
        with self.assertRaises(IndexError):
            q.dequeue()


class TestHeapTrieDSU(unittest.TestCase):
    def test_heap(self):
        h = MinHeap[int]([5, 3, 8, 1, 4])
        self.assertEqual(h.pop(), 1)
        self.assertEqual(h.pop(), 3)
        h.push(2)
        self.assertEqual(h.pop(), 2)

    def test_trie(self):
        t = Trie(["apple", "app", "ape", "bat"])
        self.assertTrue(t.search("app"))
        self.assertFalse(t.search("ap"))
        self.assertTrue(t.starts_with("ap"))
        words = t.words_with_prefix("ap")
        self.assertIn("app", words)
        self.assertIn("apple", words)

    def test_dsu(self):
        ds = DisjointSet()
        for x in range(5):
            ds.make_set(x)
        ds.union(0, 1)
        ds.union(1, 2)
        ds.union(3, 4)
        self.assertEqual(ds.find(0), ds.find(2))
        self.assertNotEqual(ds.find(0), ds.find(3))


if __name__ == "__main__":
    unittest.main()