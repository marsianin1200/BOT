import asyncio
import unittest

from titancode.concurrency import ThreadPool, run_with_limit


class TestThreadPool(unittest.TestCase):
    def test_thread_pool_map(self):
        def square(x: int) -> int:
            return x * x

        pool = ThreadPool(num_workers=4)
        try:
            results = pool.map(square, range(10))
        finally:
            pool.shutdown()
        self.assertEqual(results, [i * i for i in range(10)])


class TestAsyncScheduler(unittest.TestCase):
    def test_run_with_limit(self):
        async def task(x: int) -> int:
            await asyncio.sleep(0.01)
            return x * 2

        results = asyncio.run(run_with_limit((task(i) for i in range(10)), limit=3))
        self.assertEqual(results, [i * 2 for i in range(10)])


if __name__ == "__main__":
    unittest.main()