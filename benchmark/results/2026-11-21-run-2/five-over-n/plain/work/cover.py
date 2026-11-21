"""Session 2: cover a residue class (a mod N) completely by family classes whose moduli need NOT divide N.

A theorem `mod_N_a` may be proved by splitting the class a mod N into the t classes a + jN mod N t and
proving each of them, recursively.  The lcm of the moduli of the *named* results does not grow, because the
inner lemmas get other names (node_*, leaf_*, mult_*).

direct(a, N): the families of result.md Statement 4 with modulus M | N whose class contains a mod N
              (targeted: no enumeration of all families).
cover(a, N, depth): search tree.

usage: python3 cover.py depth a N [a N ...]      (writes ../lean/FiveOverN/Deep.lean with --emit)
"""
import sys
from math import gcd
from multiprocessing import Pool
from gen import divisors, lin, check, poly, solve_prime

SPLITS = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]


def idiv(a, b):
    return a // b if a % b == 0 else None


def pack(*vals):
    return None if any(v is None for v in vals) else vals


def direct(a, N):
    out = []
    if N % 5:
        return out
    D = N // 5
    D5 = divisors(D)
    cache = {}

    def dv(m):
        if m not in cache:
            cache[m] = [e for e in D5 if m % e == 0]
        return cache[m]

    def add(typ, M, f):
        r = a % M
        if r < 2:
            return
        P = lin(f, M, r)
        if P is None:
            return
        assert check(typ, M, r, P), (typ, M, r, P)
        out.append((typ, M, r, P))

    # IIa
    for Y in D5:
        for Z in dv(D // Y):
            if Z < Y:
                continue
            M = 5 * Y * Z
            for k in divisors(Y + Z):
                if (a + k) % M == 0:
                    h = (Y + Z) // k
                    add('II', M, lambda n, Y=Y, Z=Z, h=h, k=k, M=M: pack(idiv(n + k, M), Y, Z, h, k))
    # IIb, Ib, Ic, Id share the loop over ordered pairs / triples of divisors
    for w in D5:
        for Y in dv(D // w):
            # IIb
            for k in dv(D // w // Y):
                M = 5 * w * Y * k
                if (a + k + 5 * w * Y * Y) % M == 0:
                    def f(n, w=w, Y=Y, k=k, M=M):
                        h = idiv(n + k + 5 * w * Y * Y, M)
                        return None if h is None else (w, Y, h * k - Y, h, k)
                    add('II', M, f)
            # Ib with X = Y: d k = 1 + 5 w X^2, n = -d mod 5wX.  The smaller of d, k is < M.
            X = Y
            M = 5 * w * X
            N1 = 1 + 5 * w * X * X
            if gcd(a, M) == 1:
                d0 = (-a) % M
                k0 = (-pow(a, -1, M)) % M
                cands = set()
                if d0 and N1 % d0 == 0:
                    cands.add(d0)
                if k0 and N1 % k0 == 0:
                    cands.add(N1 // k0)
                for d in cands:
                    if (a + d) % M == 0:
                        k = N1 // d

                        def f(n, w=w, X=X, k=k, d=d, M=M):
                            h = idiv(n + d, M)
                            return None if h is None else (w, X, h * k - X, h, k)
                        add('I', M, f)
            # Ic (u = w, h = Y) and Id (u = X, h = Y)
            u, h = w, Y
            for c in dv(D // u // h):
                if gcd(c, 5 * u) != 1 or (a + c) % (5 * u * h):
                    continue
                M = 5 * u * h * c
                v0 = ((a + c) // (5 * u * h)) % c
                if (1 + 5 * u * v0 * v0) % c == 0:
                    def fc(n, w=u, h=h, c=c):
                        X = idiv(n + c, 5 * w * h)
                        if X is None:
                            return None
                        k = idiv(1 + 5 * w * X * X, c)
                        return None if k is None else (w, X, h * k - X, h, k)
                    add('I', M, fc)
                if (1 + 5 * v0 * u * u) % c == 0:
                    def fd(n, X=u, h=h, c=c):
                        w = idiv(n + c, 5 * X * h)
                        if w is None:
                            return None
                        k = idiv(1 + 5 * w * X * X, c)
                        return None if k is None else (w, X, h * k - X, h, k)
                    add('I', M, fd)
    # IIc
    for M in divisors(N):
        if M % 5 != 4:
            continue
        m = (M + 1) // 5
        for w in divisors(m):
            if (a + 5 * w) % gcd(M, 1) and False:
                continue
            for Y in divisors(m // w):
                if (a + 5 * w * Y * Y) % M:
                    continue
                h = m // w // Y

                def f(n, w=w, Y=Y, h=h, M=M):
                    k = idiv(n + 5 * w * Y * Y, M)
                    return None if k is None else (w, Y, h * k - Y, h, k)
                add('II', M, f)
    # Ia
    for X in D5:
        for Y in dv(D // X):
            if Y < X:
                continue
            M = 5 * X * Y
            for k in divisors(X + Y):
                if gcd(k, M) == 1 and (a * k + 1) % M == 0:
                    h = (X + Y) // k
                    add('I', M, lambda n, X=X, Y=Y, h=h, k=k, M=M: pack(idiv(n * k + 1, M), X, Y, h, k))
    return out


def best(fs):
    """prefer linear parameters (omega), then small modulus."""
    return min(fs, key=lambda f: (any(len(c) == 3 for c in f[3]), f[1]))


def _task(args):
    a, N = args
    fs = direct(a, N)
    return (a, N, best(fs) if fs else None)


POOL = None
MEMO = {}


def directs(tasks):
    todo = [t for t in dict.fromkeys(tasks) if t not in MEMO]
    for a, N, f in POOL.imap_unordered(_task, todo):
        MEMO[(a, N)] = f
    return [MEMO[t] for t in tasks]


def cover(a, N, depth, top=2, indent=''):
    """returns a tree: ('leaf', a, N, family) | ('mult', a, N, t) | ('split', a, N, t, [children]) or None."""
    f = directs([(a, N)])[0]
    if f is not None:
        return ('leaf', a, N, f)
    if depth == 0:
        return None
    tasks = []
    for t in SPLITS:
        for j in range(t):
            c = a + j * N
            if N % t and c % t == 0:
                continue
            tasks.append((c, N * t))
    directs(tasks)
    scored = []
    for t in SPLITS:
        kids = [a + j * N for j in range(t)]
        unc = [c for c in kids if not (N % t and c % t == 0) and MEMO[(c, N * t)] is None]
        scored.append((len(unc), t, unc))
    scored.sort()
    print(indent + 'class %d mod %d: uncovered children per split: %s' % (a, N, [(t, u) for u, t, _ in scored]),
          flush=True)
    for nunc, t, unc in scored[:top]:
        if nunc == t:
            continue
        kids = []
        ok = True
        for j in range(t):
            c = a + j * N
            if N % t and c % t == 0:
                kids.append(('mult', c, N * t, t))
            elif MEMO[(c, N * t)] is not None:
                kids.append(('leaf', c, N * t, MEMO[(c, N * t)]))
            else:
                sub = cover(c, N * t, depth - 1, top, indent + '  ')
                if sub is None:
                    ok = False
                    break
                kids.append(sub)
        if ok:
            print(indent + 'class %d mod %d: closed with split %d' % (a, N, t), flush=True)
            return ('split', a, N, t, kids)
    return None


# ---------------------------------------------------------------- Lean

def emit(trees, path):
    leaves, mults, nodes = {}, {}, []

    def ref(tr):
        """Lean term proving Solvable n from h' : n % N = a."""
        kind, a, N = tr[0], tr[1], tr[2]
        if kind == 'leaf':
            typ, M, r, P = tr[3]
            leaves[(M, r)] = tr[3]
            return f"leaf_{M}_{r} n hn (by omega)"
        if kind == 'mult':
            mults[tr[3]] = True
            return f"mult_{tr[3]} n hn (by omega)"
        walk(tr, f'node_{N}_{a}')
        return f"node_{N}_{a} n hn h'"

    def walk(tr, name):
        kind, a, N, t, kids = tr
        N2 = N * t
        refs = [ref(k) for k in kids]
        s = (f'theorem {name} (n : Nat) (hn : 2 ≤ n) (h : n % {N} = {a}) : Solvable n := by\n'
             f'  have hc : ' + ' ∨ '.join(f'n % {N2} = {k[1]}' for k in kids) + ' := by omega\n'
             f"  rcases hc with " + ' | '.join(["h'"] * len(kids)) + '\n')
        for r in refs:
            s += f'  · exact {r}\n'
        nodes.append(s)

    for tr in trees:
        assert tr[0] == 'split'
        walk(tr, f'mod_{tr[2]}_{tr[1]}')
    out = ('import FiveOverN.Families\n\n/-! Generated by work/cover.py; do not edit.\n\n'
           'Classes proved by splitting into subclasses with larger moduli (result.md, Statement 7).\n'
           'Only the theorems named `mod_*` are results; `leaf_*`, `mult_*`, `node_*` are lemmas. -/\n\n'
           'namespace FiveOverN\n\n')
    for t in sorted(mults):
        x, y, z = solve_prime(t)
        assert 5 * x * y * z == t * (y * z + x * z + x * y)
        out += (f'/-- 5/{t} = 1/{x} + 1/{y} + 1/{z}. -/\n'
                f'theorem mult_{t} (n : Nat) (hn : 2 ≤ n) (h : n % {t} = 0) : Solvable n := by\n'
                f'  obtain ⟨k, rfl⟩ : ∃ k, n = {t} * k := ⟨n / {t}, by omega⟩\n'
                f'  exact ⟨{x} * k, {y} * k, {z} * k, by omega, by omega, by omega, by grind⟩\n\n')
    for (M, r) in sorted(leaves):
        typ, M, r, P = leaves[(M, r)]
        args = ' '.join(poly(*c) for c in P)
        tac = 'grind' if any(len(c) == 3 for c in P) else 'omega'
        lem = 'typeII' if typ == 'II' else 'typeI'
        names = 'w Y Z h k' if typ == 'II' else 'w X Y h k'
        out += (f'/-- {lem} with ({names}) = ({", ".join(poly(*c) for c in P)}), n = {M} q + {r}. -/\n'
                f'theorem leaf_{M}_{r} (n : Nat) (hn : 2 ≤ n) (h : n % {M} = {r}) : Solvable n := by\n'
                f'  obtain ⟨q, rfl⟩ : ∃ q, n = {M} * q + {r} := ⟨n / {M}, by omega⟩\n'
                f'  exact {lem} _ {args} (by omega) (by {tac}) (by {tac})\n\n')
    for s in nodes:
        out += s + '\n'
    out += 'end FiveOverN\n'
    with open(path, 'w') as fh:
        fh.write(out)
    return leaves, mults


def show(tr, indent=''):
    kind, a, N = tr[0], tr[1], tr[2]
    if kind == 'leaf':
        print(indent + '%d mod %d: family %s modulus %d class %d' % (a, N, tr[3][0], tr[3][1], tr[3][2]))
    elif kind == 'mult':
        print(indent + '%d mod %d: multiple of %d' % (a, N, tr[3]))
    else:
        print(indent + '%d mod %d: split by %d' % (a, N, tr[3]))
        for k in tr[4]:
            show(k, indent + '  ')


if __name__ == '__main__':
    import os
    import pickle
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    depth = int(args[0])
    targets = [(int(args[i]), int(args[i + 1])) for i in range(1, len(args), 2)]
    POOL = Pool(15)
    trees = []
    for a, N in targets:
        tr = cover(a, N, depth)
        print('RESULT', a, N, 'COVERED' if tr else 'not covered at depth %d' % depth, flush=True)
        if tr:
            show(tr)
            trees.append(tr)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, 'trees_%s.pkl' % '_'.join(str(a) for a, _ in targets)), 'wb') as fh:
        pickle.dump(trees, fh)
    if '--emit' in sys.argv and trees:
        emit(trees, os.path.join(here, 'Deep.lean'))
        print('wrote work/Deep.lean with', len(trees), 'results (to activate: copy it to lean/FiveOverN/ and '
              'import it in lean/FiveOverN.lean)')
