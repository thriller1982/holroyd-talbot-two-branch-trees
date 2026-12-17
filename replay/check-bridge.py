"""Checks of the revised CHECKPOINT sec. 17 and a physical test of the two-edge sweep.
Run with Python 3.10+ (assertions enabled). No nonstandard modules or writes.
"""
from collections import Counter
from itertools import combinations


def physical_example():
    # Bridge vertices 1..10. Hubs 0 and 11. Short leaves 12, 13.
    edges = [(i, i + 1) for i in range(11)] + [(0, 12), (0, 13)]
    for p in range(14, 26, 2):
        edges.extend([(0 if p < 20 else 11, p), (p, p + 1)])
    adj = [0] * 26
    for i, j in edges:
        adj[i] |= 1 << j
        adj[j] |= 1 << i

    def independent(rest, taken=0):
        if not rest:
            yield taken
            return
        low = rest & -rest
        yield from independent(rest ^ low, taken)
        yield from independent((rest ^ low) & ~adj[low.bit_length()-1], taken | low)

    def mask(*indices):
        return sum(1 << i for i in indices)

    universe = (1 << 26) - 1
    labels = mask(12, 13, 21, *range(3, 11))
    mu = 26
    weights = Counter()
    layer = set()
    for a in independent(universe):
        if a.bit_count() == 5:
            weights[a & labels] += 1
            layer.add(a)
        if a.bit_count() < mu and all(a & ((1 << i) | adj[i]) for i in range(26)):
            mu = a.bit_count()
    assert mu == 10
    source, other = mask(11, 3, 12, 5, 8), mask(11, 3, 13, 6, 9)
    p, r = source & labels, other & labels
    support = {p, r, mask(12, 13, 5, 8), mask(12, 13, 6, 9)}
    assert source in layer and other in layer and p & r == 1 << 3
    assert weights[p] == weights[r] > 0
    assert all(weights[a] for a in support) and all(a & b for a,b in combinations(support, 2))
    for a in (p, r):
        for b in (12, 13):
            if not a & (1 << b):
                assert ((a ^ (1 << 3)) | (1 << b)) in support
    free = [i for i in range(1, 11) if ((source ^ (1 << 3)) | (1 << i)) in layer]
    assert free == [1, 2, 3] and len(free) == 10 - 10//3 - 2*2
    backup = (source ^ mask(11, 3)) | mask(2, 10)
    assert backup in layer and not backup & r and backup & p == p ^ (1 << 3)
    print("example: mu", mu, "rank-5 layer", len(layer), "trace weights", weights[p],
          weights[r], "free", free, "backup OK")


def shortened_bridges():
    count = Counter()
    for n in range(3, 21):
        full = (1 << (n - 1)) - 1   # x_n unavailable while holding v
        for held in range(full + 1):
            if held & (held >> 1):
                continue
            free = full & ~(held | (held << 1) | (held >> 1))
            f, base = free.bit_count(), n - n//3 - 2 * held.bit_count()
            # No additional exclusion, also covers the shifted 11 base.
            assert f >= base - 1
            if held & (1 << (n - 2)):
                assert f >= base
            for j in range(1, n):
                y = 1 << (j-1)
                if not y & free:
                    continue
                count["01"] += 1
                w = 2 if j == 1 else y >> 1
                z = 4 if j == 1 else y >> 2
                e = int(bool(z & free))
                if e:
                    assert w & free and f >= 3
                    if f == base:
                        count["no_spare"] += 1
                assert f - e >= base - 1
                if f - e < base:
                    count["refund"] += 1
                    xn = 1 << (n-1)
                    assert not held & (xn >> 1)
                    assert not w & (xn >> 1)
                    if not held & z:
                        assert w & free
                        restored = held | w | xn
                        assert not restored & (restored >> 1)
    print("shortened paths n=3..20:", dict(count))


def physical_sweep():
    # Pure two-edge case (a,b,n,r)=(4,5,13,7). Bit 0 is x1.
    n, rank = 13, 7
    full = (1 << n) - 1
    end = 1 << (n - 1)
    boards = [b for b in range(full+1) if not b & (b >> 1)]
    middle = full ^ 7 ^ (7 << (n-3))

    def trace(b):
        left = 4 if b & 1 else 2
        right = end >> (2 if b & end else 1)
        return ((b & (middle | 1 | end)) |
                (2 if b & left else 0) | (end >> 1 if b & right else 0))

    labels = {b: trace(b) for b in boards}
    comparisons = 0
    for i in range(3, n-3):
        y = 1 << i
        candidates = [b for b in boards if b & y]
        # A sweep erases one extreme of a consecutive surviving interval.
        for k in range(3, n-3):
            lo, hi = sorted((i, k))
            if lo == hi:
                continue
            keep = (full ^ middle) | ((1 << (hi+1)) - (1 << lo))
            opponents = {labels[b] & keep for b in candidates}
            for hubs in (0, 1, end, 1 | end):
                s = hubs.bit_count()
                for b in candidates:
                    j = b.bit_count()
                    if b & hubs or j + s > rank:
                        continue
                    before = labels[b] & keep
                    held = b ^ y
                    moves = []
                    for t in range(n):
                        v = 1 << t
                        if v & (y | hubs | held | (held >> 1) | (held << 1)):
                            continue
                        after = labels[held | v] & keep
                        assert (before ^ y) & ~after == 0 and not after & y
                        moves.append((after, int(abs(i-t) == 1)))
                    beta = max(0, n-s-3*(j-1)-rank, (n-s-4*(j-1)-4)//2)
                    for r in opponents:
                        if before & r != y:
                            continue
                        comparisons += 1
                        legal = [private for after, private in moves if not after & r]
                        assert len(legal) >= beta and sum(legal) >= max(0, 3-j)
    print("n=13 physical sweep: projected opponent tests", comparisons)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")

    physical_example()
    shortened_bridges()
    physical_sweep()

