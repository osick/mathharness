"""Residual-only cover: M = 278460*Q.  Everything outside the class 1 mod 278460 is covered by the 38
family classes of cover_278460.json (plus mod_p_0, p | 278460).  Here only the residues
n = 1 + 278460*k, k in [0, Q), are tracked.

Usage: python3 rescover.py Q out.json cands1.pkl [cands2.pkl ...]
  candsX.pkl: dict (m, r) -> fam as written by cand_time.py; classes with m not dividing 278460*Q
  are ignored.
Output json: the 38 base classes + the chosen residual classes (same format as search.py).
Prints the uncovered k (those with gcd(1+278460k, Q) = 1).
"""
import sys, json, pickle
from math import gcd
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from search import check

BASE = 278460


def main():
    Q = int(sys.argv[1])
    M = BASE * Q
    cands = {}
    for fn in sys.argv[3:]:
        for k, v in pickle.load(open(fn, "rb")).items():
            if M % k[0] == 0 and k not in cands:
                cands[k] = v
    # residual k-classes
    res = []  # (m, r, kmod, k0)
    for (m, r) in cands:
        g = gcd(m, BASE)
        if (r - 1) % g:
            continue
        m1 = m // g
        if m1 == 1:
            raise SystemExit("class covers 1 mod 278460 ?! %r" % ((m, r),))
        assert Q % m1 == 0
        k0 = ((r - 1) // g) * pow((BASE // g) % m1, -1, m1) % m1
        assert (1 + BASE * k0 - r) % m == 0
        res.append((m, r, m1, k0))
    res.sort()
    base = bytearray(Q)
    for k in range(Q):
        if gcd(1 + BASE * k, Q) != 1:
            base[k] = 1
    cov = bytearray(base)
    chosen = []
    for (m, r, m1, k0) in res:
        sl = cov[k0::m1]
        if 0 in sl:
            chosen.append((m, r, m1, k0))
            cov[k0::m1] = b"\x01" * len(sl)
    cnt = [0] * Q
    for (m, r, m1, k0) in chosen:
        for i in range(k0, Q, m1):
            cnt[i] += 1
    final = []
    for (m, r, m1, k0) in sorted(chosen, reverse=True):
        if all(cnt[i] >= 2 or base[i] for i in range(k0, Q, m1)):
            for i in range(k0, Q, m1):
                cnt[i] -= 1
        else:
            final.append((m, r))
    final.sort()
    unc = [k for k in range(Q) if not cov[k]]
    ncop = sum(1 for k in range(Q) if not base[k])
    for (m, r) in final:
        check(m, r, cands[(m, r)])
    print("Q", Q, "M", M, "residual candidates", len(res), "chosen", len(final))
    print("uncovered k:", len(unc), "of", ncop, "coprime residual classes; share of all coprime classes mod M: %.3e"
          % (len(unc) / (ncop * 55296)))
    print("uncovered n mod M:", [1 + BASE * k for k in unc][:60])
    print("uncovered k mod prime factors:", [(k, [(q, (1 + BASE * k) % q) for q in (7, 11, 19, 23, 29, 31, 37, 41, 43, 47) if Q % q == 0]) for k in unc][:60])
    basecover = json.load(open(__file__.rsplit("/", 1)[0] + "/cover_278460.json"))
    out = basecover + [dict(m=m, r=r, fam=cands[(m, r)]) for (m, r) in final]
    json.dump(out, open(sys.argv[2], "w"))


main()
