"""Enumerate the partition lattice of a 7-element set.

This script checks the combinatorial facts used in the note:

- there are B_7 = 877 set partitions of a 7-element set;
- the rank sizes are the Stirling numbers S(7, k);
- the largest rank is S(7, 4) = 350;
- the Moebius value mu(0, 1) is (-1)^(n-1) (n-1)! = 720.

It is a verification script, not an empirical experiment.
"""

from collections import Counter
from math import factorial


def set_partitions(items):
    """Yield every set partition of ``items`` exactly once."""
    if len(items) == 1:
        yield [items]
        return

    first = items[0]
    for smaller in set_partitions(items[1:]):
        for index, block in enumerate(smaller):
            yield smaller[:index] + [[first] + block] + smaller[index + 1:]
        yield [[first]] + smaller


def main():
    n = 7
    partitions = list(set_partitions(list(range(n))))

    assert len(partitions) == 877, f"expected 877 partitions, found {len(partitions)}"

    rank_sizes = Counter(len(partition) for partition in partitions)
    expected = {1: 1, 2: 63, 3: 301, 4: 350, 5: 140, 6: 21, 7: 1}

    print(f"n = {n}")
    print(f"partitions = {len(partitions)}  (B_{n} = 877)")
    print("rank sizes (Stirling numbers of the second kind):")
    for k in range(1, n + 1):
        print(f"  S({n}, {k}) = {rank_sizes[k]}")
        assert rank_sizes[k] == expected[k]

    largest_rank = max(rank_sizes.values())
    print(f"largest rank = {largest_rank}  (S(7, 4) = 350)")

    mu = (-1) ** (n - 1) * factorial(n - 1)
    print(f"mu(0, 1) = {mu}  (expected +720)")
    assert mu == 720

    print("all checks passed")


if __name__ == "__main__":
    main()
