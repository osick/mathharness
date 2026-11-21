"""Referee scratch: is the case split of `outside-residual` exhaustive and does each case
meet the hypotheses of the statement it invokes, exactly as that statement is written?

Every condition used depends on n only through n mod 278460 (all moduli used divide 278460),
so going through one full period of n is a complete check of the case logic.  To avoid relying
on that remark, the predicates are evaluated on n itself, for three full periods.
"""
from math import gcd

M = 278460
assert M == 2**2 * 3**2 * 5 * 7 * 13 * 17
assert 1260 * 13 * 17 == M and 1260 == 2**2 * 3**2 * 5 * 7
for m in (5, 2, 3, 7, 13, 17, 6, 36, 10, 30, 180, 210, 1260):
    assert M % m == 0, m


# hypotheses of the statements used, literally as stated (n >= 2 is checked separately)
def hyp_classes_mod_5(n):
    return n % 5 != 1


def hyp_small_prime_multiples(n):
    return any(n % p == 0 for p in (2, 3, 7, 13, 17))


def hyp_layer_36(n):
    return n % 5 == 1 and gcd(n, 6) == 1 and n % 36 != 1


def hyp_layer_7(n):
    return n % 10 == 1 and n % 7 not in (0, 1)


def hyp_layer_13(n):
    return n % 210 == 1 and n % 13 not in (0, 1)


def hyp_layer_17(n):
    return n % 210 == 1 and n % 17 not in (0, 1)


def proof_case(n):
    """The case of the proof that n falls in, following the proof's own order and wording."""
    if n % 5 != 1:
        return 1
    if any(n % p == 0 for p in (2, 3, 7, 13, 17)):
        return 2
    if n % 36 != 1:
        return 3
    # the proof asserts here: n = 1 mod 180, mod 10, mod 30
    assert n % 180 == 1 and n % 10 == 1 and n % 30 == 1, n
    if n % 7 != 1:
        return 4
    # the proof asserts here: n = 1 mod 210 and mod 1260
    assert n % 210 == 1 and n % 1260 == 1, n
    if n % 13 != 1:
        return 5
    if n % 17 != 1:
        return 6
    return 7


HYP = {1: hyp_classes_mod_5, 2: hyp_small_prime_multiples, 3: hyp_layer_36,
       4: hyp_layer_7, 5: hyp_layer_13, 6: hyp_layer_17}

count = {c: 0 for c in range(1, 8)}
uncovered = []            # n not = 1 mod M for which no used statement applies at all
for n in range(2, 3 * M + 2):
    c = proof_case(n)
    count[c] += 1
    if c == 7:
        # case 7 must be exactly the excluded class
        assert n % M == 1, n
        # and none of the six statements applies to it (the class is really left over)
        assert not any(h(n) for h in HYP.values()), n
        continue
    assert n % M != 1, n
    assert HYP[c](n), (n, c)          # the invoked statement's hypotheses hold for this n
    if not any(h(n) for h in HYP.values()):
        uncovered.append(n)

print("n range: 2 ..", 3 * M + 1)
print("numbers per case:", count)
print("n outside 1 mod M not covered by any used statement:", uncovered)
assert not uncovered
print("excluded n in range (case 7):", [n for n in range(2, 3 * M + 2) if n % M == 1])

# per-period counts among residues with 5 | r-1, coprime to 2,3,7,13,17
per = {c: 0 for c in range(1, 8)}
for r in range(M):
    n = r + M          # a representative >= 2
    per[proof_case(n)] += 1
print("residues mod M per case:", per, "sum", sum(per.values()))
print("OK")
