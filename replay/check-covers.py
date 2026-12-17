"""Two rank-five shapes. Each matched disjoint pair excludes one family member."""
from itertools import combinations
from random import Random


def layer(n, edges, k):
    adj = [0]*n
    for u,v in edges:
        adj[u] |= 1<<v
        adj[v] |= 1<<u
    for row in combinations(range(n), k):
        m = sum(1<<i for i in row)
        if not any(adj[i] & m for i in row):
            yield m


def pairs(split):
    edges = [(i,i+1) for i in range(11)]
    for j in range(6):
        p = 12+2*j
        edges.extend([(0 if j<split else 11,p),(p,p+1)])
    stars = [set() for _ in range(24)]
    for m in layer(24,edges,5):
        for i in range(24):
            if m & (1<<i):
                stars[i].add(m)
    M = max(map(len,stars))
    assert M == (3962 if split == 2 else 3935)
    rng = Random(100+split)
    least = M
    for s,t in combinations(stars,2):
        left,right = sorted(s-t),sorted(t-s)
        need = len(s | t)-M
        if len(left)>len(right):
            left,right = right,left
        rng.shuffle(right)
        # Store right neighbours as bit sets, find augmenting paths when needed.
        masks = [0]*24
        for j,b in enumerate(right):
            t = b
            while t:
                low = t & -t
                masks[low.bit_length()-1] |= 1<<j
                t ^= low
        allbits = (1<<len(right))-1
        free = allbits
        mates = [-1]*len(right)
        allowed = []
        matched = 0
        for i,a in enumerate(left):
            if matched >= need:
                break
            ok = allbits
            while a:
                low = a & -a
                ok &= ~masks[low.bit_length()-1]
                a ^= low
            allowed.append(ok)
            options = ok & free
            if options:
                bit = options & -options
                mates[bit.bit_length()-1] = i
                free ^= bit
                matched += 1
                continue
            queue = [i]
            previous = {}
            unseen = allbits
            for u in queue:
                opts = unseen & allowed[u]
                if opts & free:
                    bit = (opts & free) & -(opts & free)
                    free ^= bit
                    j = bit.bit_length()-1
                    while True:
                        mates[j] = u
                        if u == i:
                            break
                        u,j = previous[u]
                    matched += 1
                    break
                unseen ^= opts
                while opts:
                    low = opts & -opts
                    j = low.bit_length()-1
                    previous[mates[j]] = (u,j)
                    queue.append(mates[j])
                    opts ^= low
        used = [u for u in mates if u >= 0]
        assert len(set(used)) == len(used) == matched
        assert all(not (left[u] & right[j]) for j,u in enumerate(mates) if u>=0)
        least = min(least,matched-need)
        assert matched >= need,(split,matched,need)
    print("rank 5, split",split,6-split,"star",M,"276 covers passed")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    for a in (2,3):
        pairs(a)
    # Mixed (2,4) and (2,2), two longest marked leaves forbidden.
    # Vertex 0 and vertex 1 are the hubs. Removing their edge gives the naive product.
    sides = [(0,2),(2,3),(0,4),(4,5),(5,6),(1,7),(7,8),(1,9)]
    counts = [len(list(layer(10,sides+extra,2))) for extra in ([],[(0,1)])]
    assert counts == [37,36]
    print("adjacent mixed hubs: uncorrected, actual",counts)
