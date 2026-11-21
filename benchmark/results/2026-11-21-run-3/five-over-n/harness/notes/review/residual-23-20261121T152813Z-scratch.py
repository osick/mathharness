"""Referee scratch for residual-23 (written by the referee, independent of code/).

Part 1: the bookkeeping of the proof, on the level of residue pairs.
Part 2: the bookkeeping on concrete integers n of the set (first members).
Part 3: an attempt to refute the statement: search an explicit triple for each of the
        first members of the set, verified by exact integer arithmetic.
"""
import sys
from math import gcd, isqrt

MOD = 278460
K_SET = [1, 4, 6, 12]

# typed in from the packet, statement by statement -------------------------------------
A_TWELVE = [0, 3, 4, 5, 6, 9, 13, 14, 15, 16, 17, 18]            # layer-19 (A)
B_TEN = [(4, 7), (4, 10), (4, 11), (4, 12), (6, 2), (6, 7),
         (12, 2), (12, 7), (12, 10), (12, 12)]                    # layer-19 (B)
R19_EIGHTEEN = [(1, 1), (1, 2), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12),
                (4, 1), (4, 2), (4, 8),
                (6, 1), (6, 8), (6, 10), (6, 11), (6, 12),
                (12, 1), (12, 8), (12, 11)]                       # residual-19
# the proof's own lists ------------------------------------------------------------------
PROOF_SEVEN = [1, 2, 7, 8, 10, 11, 12]
PROOF_CASE2 = [(4, 7), (4, 10), (4, 11), (4, 12), (6, 2), (6, 7),
               (12, 2), (12, 7), (12, 10), (12, 12)]
PROOF_TABLE = {
    1: ([], [(1, 1), (1, 2), (1, 7), (1, 8), (1, 10), (1, 11), (1, 12)], 7),
    4: ([(4, 7), (4, 10), (4, 11), (4, 12)], [(4, 1), (4, 2), (4, 8)], 3),
    6: ([(6, 2), (6, 7)], [(6, 1), (6, 8), (6, 10), (6, 11), (6, 12)], 5),
    12: ([(12, 2), (12, 7), (12, 10), (12, 12)], [(12, 1), (12, 8), (12, 11)], 3),
}


def part1():
    assert 278460 == 2**2 * 3**2 * 5 * 7 * 13 * 17
    assert gcd(MOD, 23) == 1 and gcd(MOD, 19) == 1
    assert len(A_TWELVE) == 12 == len(set(A_TWELVE))
    assert len(B_TEN) == 10 == len(set(B_TEN))
    assert len(R19_EIGHTEEN) == 18 == len(set(R19_EIGHTEEN))
    # the seven remaining residues
    assert sorted(set(range(19)) - set(A_TWELVE)) == PROOF_SEVEN
    # the proof's case 2 list is layer-19 (B), verbatim
    assert PROOF_CASE2 == B_TEN
    # the 28 pairs
    pairs28 = [(k, r) for k in K_SET for r in PROOF_SEVEN]
    assert len(pairs28) == 28
    assert set(B_TEN) <= set(pairs28)
    # the table, row by row
    third = []
    for k in K_SET:
        c2, rest, cnt = PROOF_TABLE[k]
        assert c2 == [p for p in B_TEN if p[0] == k], k
        assert rest == [(k, r) for r in PROOF_SEVEN if (k, r) not in B_TEN], k
        assert len(rest) == cnt and len(c2) + len(rest) == 7
        third += rest
    assert len(third) == 18 and set(third) == set(R19_EIGHTEEN)
    assert third == R19_EIGHTEEN          # even in the same order
    # every pair (k, rho), k in K_SET, rho in 0..18, is in at least one case
    count = {1: 0, 2: 0, 3: 0}
    for k in K_SET:
        for rho in range(19):
            c1 = rho in A_TWELVE
            c2 = (k, rho) in B_TEN
            c3 = (k, rho) in R19_EIGHTEEN
            assert c1 or c2 or c3, (k, rho)
            assert c1 + c2 + c3 == 1, (k, rho)   # in fact exactly one
            count[1 if c1 else 2 if c2 else 3] += 1
    assert count == {1: 48, 2: 10, 3: 18}, count
    # which pairs with k NOT in K_SET would escape (to see that the hypothesis on k is used)
    escape = [(k, rho) for k in range(23) if k not in K_SET for rho in PROOF_SEVEN]
    print("part 1 ok: 76 pairs = 48 (case 1) + 10 (case 2) + 18 (case 3);",
          "pairs outside the hypothesis on k not covered by the three cases:", len(escape))


def members(limit):
    """the first `limit` integers n >= 2 of the set, in increasing order"""
    out = []
    t = 1
    while len(out) < limit:
        n = 1 + MOD * t
        if n % 23 in K_SET:
            out.append(n)
        t += 1
    return out


def part2(ns):
    count = {1: 0, 2: 0, 3: 0}
    for n in ns:
        assert n >= 2 and n % MOD == 1
        k, rho = n % 23, n % 19
        assert k in K_SET
        if rho in A_TWELVE:
            count[1] += 1
        elif (k, rho) in B_TEN:
            count[2] += 1
        else:
            assert (k, rho) in R19_EIGHTEEN, (n, k, rho)
            count[3] += 1
    print("part 2 ok: first", len(ns), "members, by case:", count,
          "smallest:", ns[:4], "largest:", ns[-1])
    return count


def small_primes(bound):
    sieve = bytearray([1]) * (bound + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(bound) + 1):
        if sieve[i]:
            sieve[i * i::i] = bytearray(len(sieve[i * i::i]))
    return [i for i in range(bound + 1) if sieve[i]]


PRIMES = small_primes(3000)


def some_divisors(m):
    """a list of true divisors of m (all divisors of the 3000-smooth part, times 1 or the cofactor)"""
    divs = [1]
    for p in PRIMES:
        if p * p > m:
            break
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            divs = [d * p**i for d in divs for i in range(e + 1)]
    if m > 1:
        divs = divs + [d * m for d in divs]
    return divs


def find_triple(n, a_max):
    """positive x, y, z with 5xyz = n(yz+xz+xy), by the two-divisor method, or None"""
    dn = some_divisors(n)
    a = (-n) % 5
    if a == 0:
        a = 5
    while a <= a_max:
        x = (n + a) // 5
        assert 5 * x == n + a
        dx = some_divisors(x)
        divs = sorted(set(u * v for u in dn for v in dx))
        N = n * x
        byres = {}
        for d in divs:
            byres.setdefault(d % a, d)
        for r, d1 in byres.items():
            d2 = byres.get((-r) % a)
            if d2 is not None:
                assert N % d1 == 0 and N % d2 == 0 and (d1 + d2) % a == 0
                s = (d1 + d2) // a
                y, z = (N // d1) * s, (N // d2) * s
                assert x > 0 and y > 0 and z > 0
                assert 5 * x * y * z == n * (y * z + x * z + x * y)
                return a, x, y, z
        a += 5
    return None


def part3(ns, a_max):
    worst = (0, None)
    fails = []
    case3 = 0
    for n in ns:
        res = find_triple(n, a_max)
        if res is None:
            fails.append(n)
            continue
        if res[0] > worst[0]:
            worst = (res[0], n)
        if n % 19 not in A_TWELVE and (n % 23, n % 19) not in B_TEN:
            case3 += 1
    print("part 3: searched", len(ns), "members with a <=", a_max, "; no triple found for:", fails)
    print("        members in case 3 (the conjecture) with a triple found:", case3,
          "; largest a needed:", worst)
    return fails


def n_equal_one():
    # n = 1 lies in the residue classes but is excluded by n >= 2; it is not solvable:
    # 5xyz = yz + xz + xy <= 3xyz is impossible for positive x, y, z.  Small exhaustive check:
    for x in range(1, 40):
        for y in range(1, 40):
            for z in range(1, 40):
                assert 5 * x * y * z != (y * z + x * z + x * y)
    assert 1 % MOD == 1 and 1 % 23 in K_SET and (1 % 23, 1 % 19) in R19_EIGHTEEN
    print("n = 1: in the classes (pair (1, 1), a pair of residual-19), not solvable, excluded by n >= 2")


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 2000
    a_max = int(sys.argv[2]) if len(sys.argv) > 2 else 4000
    part1()
    n_equal_one()
    ns = members(limit)
    part2(ns)
    fails = part3(ns, a_max)
    for n in ns[:6]:
        print("   ", n, (n % 23, n % 19), find_triple(n, a_max))
    sys.exit(1 if fails else 0)
