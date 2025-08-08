from __future__ import annotations
import asyncio
from typing import Awaitable, Iterable, List, TypeVar

T = TypeVar("T")


async def run_with_limit(tasks: Iterable[Awaitable[T]], limit: int) -> List[T]:
    if limit <= 0:
        raise ValueError("limit must be positive")
    semaphore = asyncio.Semaphore(limit)

    async def _run(task: Awaitable[T]) -> T:
        async with semaphore:
            return await task

    return await asyncio.gather(*[_run(t) for t in tasks])