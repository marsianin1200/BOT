from __future__ import annotations
import argparse
from typing import List

from titancode.algorithms import merge_sort, sieve_primes


def main(argv: List[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="titancode", description="Titanic Algorithms CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    sort_p = sub.add_parser("sort", help="Sort a list of integers")
    sort_p.add_argument("numbers", nargs="+", type=int)

    primes_p = sub.add_parser("primes", help="List primes up to N")
    primes_p.add_argument("n", type=int)

    args = parser.parse_args(argv)

    if args.command == "sort":
        sorted_list = merge_sort(args.numbers)
        print(" ".join(str(x) for x in sorted_list))
        return 0
    if args.command == "primes":
        primes = sieve_primes(args.n)
        print(" ".join(str(x) for x in primes))
        return 0

    return 1


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())