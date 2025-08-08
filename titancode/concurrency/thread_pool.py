from __future__ import annotations
import threading
from queue import Queue
from typing import Any, Callable, Generic, Iterable, List, Optional, Tuple, TypeVar

T = TypeVar("T")
R = TypeVar("R")


class Future(Generic[R]):
    def __init__(self) -> None:
        self._done = threading.Event()
        self._result: Optional[R] = None
        self._exception: Optional[BaseException] = None

    def set_result(self, result: R) -> None:
        self._result = result
        self._done.set()

    def set_exception(self, exc: BaseException) -> None:
        self._exception = exc
        self._done.set()

    def result(self, timeout: Optional[float] = None) -> R:
        if not self._done.wait(timeout):
            raise TimeoutError("future result not ready")
        if self._exception is not None:
            raise self._exception
        return self._result  # type: ignore[return-value]

    def done(self) -> bool:  # pragma: no cover - trivial
        return self._done.is_set()


class ThreadPool:
    def __init__(self, num_workers: int) -> None:
        if num_workers <= 0:
            raise ValueError("num_workers must be positive")
        self._tasks: "Queue[Tuple[Callable[..., R], Tuple[Any, ...], dict, Future[R]]]" = Queue()
        self._workers: List[threading.Thread] = []
        self._shutdown = threading.Event()
        for i in range(num_workers):
            t = threading.Thread(target=self._worker, name=f"ThreadPoolWorker-{i}", daemon=True)
            t.start()
            self._workers.append(t)

    def _worker(self) -> None:
        while not self._shutdown.is_set():
            try:
                fn, args, kwargs, fut = self._tasks.get(timeout=0.1)
            except Exception:
                continue
            try:
                res = fn(*args, **kwargs)
                fut.set_result(res)
            except BaseException as exc:
                fut.set_exception(exc)
            finally:
                self._tasks.task_done()

    def submit(self, fn: Callable[..., R], *args: Any, **kwargs: Any) -> Future[R]:
        fut: Future[R] = Future()
        self._tasks.put((fn, args, kwargs, fut))
        return fut

    def map(self, fn: Callable[[T], R], iterable: Iterable[T]) -> List[R]:
        futures = [self.submit(fn, item) for item in iterable]
        return [f.result() for f in futures]

    def shutdown(self, wait: bool = True) -> None:
        self._shutdown.set()
        if wait:
            for t in self._workers:
                t.join(timeout=0.5)