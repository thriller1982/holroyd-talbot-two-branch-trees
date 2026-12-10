"""Finite coefficient audit of the literal (uncontracted) bridge weights."""
from functools import lru_cache
from math import comb

@lru_cache(maxsize=1024)
def side(a, e, l):
    # Hub absent: a-1 edges and one possibly-unavailable marked parent.
    # Hub present: hub plus a-1 unmarked isolated leaves, if allowed.
    p = [comb(a-1, i)*2**i for i in range(a)] + [0]
    if not l:
        for i in range(a, 0, -1):
            p[i] += p[i-1]
    if not e:
        for i in range(1, a+1):
            p[i] += comb(a-1, i-1)
    return tuple(p)

def main():
    profiles = checks = 0
    for m in range(4, 61):
        r_cap = (2*m+2)//3
        first_fail = None
        for a in range(2, m//2+1):
            b = m-a
            for left in range(4):
                for right in range(4):
                    e, l = divmod(left, 2)
                    f, t = divmod(right, 2)
                    p, q = side(a,e,l), side(b,f,t)
                    c = [0]*(m+1)
                    for i,x in enumerate(p):
                        for j,y in enumerate(q):
                            c[i+j] += x*y
                    minimum_trace = max(1,e+l+f+t)
                    profiles += 1
                    for j in range(1, max(0,r_cap-minimum_trace)+1):
                        assert c[j] >= c[j-1], (m,a,left,right,j)
                        checks += 1
                    for j in range(1,m+1):
                        if c[j] < c[j-1]:
                            this = j+minimum_trace
                            first_fail = this if first_fail is None else min(first_fail,this)
                            break
        assert first_fail == r_cap+1, (m,r_cap,first_fail)
        # Exact inversion of floor((m+ceil(n/3))/2) <= r_cap.
        cutoff = 6*r_cap-3*m+3
        for n in (cutoff, cutoff+1):
            actual = (m+(n+2)//3)//2
            assert (actual<=r_cap) == (n<=cutoff)
    print(f"{profiles} actual arm coefficient profiles; {checks} exact increments; all 57 bridge cutoffs")

if __name__ == "__main__":
    main()
