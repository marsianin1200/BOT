from __future__ import annotations
from typing import List, Sequence, TypeVar

T = TypeVar("T")


def merge_sort(arr: Sequence[T]) -> List[T]:
    a = list(arr)
    if len(a) <= 1:
        return a
    mid = len(a) // 2
    left = merge_sort(a[:mid])
    right = merge_sort(a[mid:])
    return _merge(left, right)


def _merge(left: List[T], right: List[T]) -> List[T]:
    i = j = 0
    result: List[T] = []
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def quick_sort(arr: Sequence[T]) -> List[T]:
    a = list(arr)
    _quick_sort_3way(a, 0, len(a) - 1)
    return a


def _quick_sort_3way(a: List[T], lo: int, hi: int) -> None:
    if lo >= hi:
        return
    lt, i, gt = lo, lo + 1, hi
    pivot = a[lo]
    while i <= gt:
        if a[i] < pivot:
            a[lt], a[i] = a[i], a[lt]
            lt += 1
            i += 1
        elif a[i] > pivot:
            a[i], a[gt] = a[gt], a[i]
            gt -= 1
        else:
            i += 1
    _quick_sort_3way(a, lo, lt - 1)
    _quick_sort_3way(a, gt + 1, hi)


def heap_sort(arr: Sequence[T]) -> List[T]:
    a = list(arr)
    n = len(a)
    for i in range(n // 2 - 1, -1, -1):
        _sift_down(a, i, n)
    for end in range(n - 1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _sift_down(a, 0, end)
    return a


def _sift_down(a: List[T], start: int, end: int) -> None:
    root = start
    while True:
        child = 2 * root + 1
        if child >= end:
            break
        if child + 1 < end and a[child] < a[child + 1]:
            child += 1
        if a[root] < a[child]:
            a[root], a[child] = a[child], a[root]
            root = child
        else:
            break