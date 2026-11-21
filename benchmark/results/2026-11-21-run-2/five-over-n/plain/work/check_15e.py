"""Session 6.  Numerical check of result.md Statement 15 (e).
(=>) for every Ib class (r, m, w, X, d) of level 5^v from the enumeration (tree5b.ib_level): the shape of (i),
     and if i = v_5(w) <= 1:  d = R_m(u) or k = R_m(u^-1)  (u = r);  if i >= 2: r mod 5^v0 is reached at level v0.
(<=) brute force at the levels v = 2, 3: the set of u with R_m(u) | N or R_m(u^-1) | N over all (e, w', X') in a
     box equals the set of residues reached by the classes with i <= 1.
usage: python3 check_15e.py vmax"""
import sys
import tree5b


def crt_R(u, P, m):
    """the integer in [1, P m) that is = -u mod P and = -1 mod m"""
    x = (-u) % P
    if m > 1:
        x += P * (((-1 - x) * pow(P, -1, m)) % m)
    assert x % P == (-u) % P and (x + 1) % m == 0 and 0 < x < P * m
    return x


def v5(n):
    c = 0
    while n % 5 == 0:
        n //= 5
        c += 1
    return c


if __name__ == '__main__':
    vmax = int(sys.argv[1])
    reached_low = {}
    for v in range(2, vmax + 1):
        P = 5 ** v
        cls = tree5b.ib_level(v)
        low = set()
        nhigh = 0
        for r, m, w, X, d in cls:
            i = v5(w)
            w1, X1 = w // 5 ** i, X // 5 ** v5(X)
            assert v5(X) == v - 1 - i and w1 * X1 == m
            e = 2 * v - 1 - i
            N = 1 + 5 ** e * w1 * X1 * X1
            k = N // d
            assert d * k == N
            if i <= 1:
                assert d == crt_R(r, P, m) or k == crt_R(pow(r, -1, P), P, m), (v, r, m, w, X, d)
                low.add(r)
            else:
                v0 = (e + 2) // 2
                assert v0 < v and (r % 5 ** v0) in reached_low[v0], (v, r, v0)
                nhigh += 1
        reached_low[v] = low
        msg = ''
        if v <= 3:
            brute = set()
            for e in (2 * v - 2, 2 * v - 1):
                wmax = 2 * 5 ** (e - 2) + 2
                for w1 in range(1, wmax + 1):
                    if w1 % 5 == 0:
                        continue
                    for X1 in range(1, 4 * 5 ** (e - 2) + 4):
                        if X1 % 5 == 0:
                            continue
                        m = w1 * X1
                        N = 1 + 5 ** e * w1 * X1 * X1
                        for u in range(1, P, 5):
                            if N % crt_R(u, P, m) == 0 or N % crt_R(pow(u, -1, P), P, m) == 0:
                                brute.add(u)
            assert brute == low, (sorted(brute), sorted(low))
            msg = '; brute force of (ii) in the box gives the same %d residues' % len(brute)
        print('level %d: %d Ib classes, %d with i <= 1 checked against (ii), %d with i >= 2 inside lower balls%s'
              % (v, len(cls), len(cls) - nhigh, nhigh, msg), flush=True)
