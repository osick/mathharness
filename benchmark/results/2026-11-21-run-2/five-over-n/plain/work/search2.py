"""General families.  5x = n + c,  x = al1*be1 = al2*be2,  n^e1*al1 + n^e2*al2 = c*e.
Each al_i is either a numeral a (kind 'N') or the cofactor x/a (kind 'C').
A residue class r mod M is covered if for n = M q + r all quantities are integer polynomials in q.
We enumerate, for a given L, all (c, e1, k1, a1, e2, k2, a2) and residues r mod M | L.
"""
import sys
from math import gcd
from search import divisors, lcm


def gen_families(L, targets=None):
    """yield (c,(e1,k1,a1),(e2,k2,a2),M,r). M | L. If targets given (set of residues mod L),
    only yield families hitting a target."""
    D = divisors(L // 5)
    DL = [c for c in divisors(L) if c % 5]
    out = []
    specs = [(e, k, a) for e in (0, 1) for k in 'NC' for a in D]
    for i1, s1 in enumerate(specs):
        e1, k1, a1 = s1
        for s2 in specs[i1:]:
            e2, k2, a2 = s2
            if e1 == 1 and e2 == 1:
                continue
            l = lcm(a1, a2)
            if L % (5 * l):
                continue
            for c in DL:
                # modulus needed: x mod (l * c * (a's for cofactor kinds)) roughly; take
                # Mx = lcm(l, a1*c if k1=='C' else 1, a2*c if k2=='C' else 1, c)
                Mx = l
                Mx = lcm(Mx, a1 * c if k1 == 'C' else 1)
                Mx = lcm(Mx, a2 * c if k2 == 'C' else 1)
                M = lcm(5 * Mx, c)
                if L % M:
                    continue
                for r in range((-c) % (5 * l), M, 5 * l):
                    x = (r + c) // 5
                    v1 = (a1 if k1 == 'N' else x // a1) * (r if e1 else 1)
                    v2 = (a2 if k2 == 'N' else x // a2) * (r if e2 else 1)
                    if (v1 + v2) % c == 0:
                        out.append((c, s1, s2, M, r))
    return out


if __name__ == '__main__':
    L = int(sys.argv[1])
    fams = gen_families(L)
    print(len(fams), 'families')
    cov = bytearray(L)
    for f in fams:
        M, r = f[3], f[4]
        cov[r::M] = b'\x01' * len(range(r, L, M))
    cop = [i for i in range(L) if gcd(i, L) == 1 and i % 5 == 1]
    unc = [i for i in cop if not cov[i]]
    print('coprime classes = 1 mod 5:', len(cop), 'uncovered', len(unc), unc[:60])
