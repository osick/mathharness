"""Re-compute the two scores from the theorem names in lean/FiveOverN/*.lean, and (with --axioms)
ask Lean for the axioms of every theorem and re-check every statement.

usage: python3 score.py [--axioms]      (run from anywhere; `lake build` must have been run)
"""
import glob
import os
import re
import subprocess
import sys
from math import gcd

here = os.path.dirname(os.path.abspath(__file__))
lean = os.path.join(here, '..', 'lean')
thms = []
for fn in sorted(glob.glob(os.path.join(lean, 'FiveOverN', '*.lean'))):
    for m in re.finditer(r'^theorem mod_(\d+)_(\d+) ', open(fn).read(), re.M):
        thms.append((int(m.group(1)), int(m.group(2))))
assert len(set(thms)) == len(thms), 'duplicate theorem names'
L = 1
for M, r in thms:
    L = L * M // gcd(L, M)
print(len(thms), 'theorems, L =', L)
cov = bytearray(L)
for M, r in thms:
    cov[r % M::M] = b'\x01' * len(range(r % M, L, M))
tot = sum(cov)
cop = [i for i in range(L) if gcd(i, L) == 1]
unc = [i for i in cop if not cov[i]]
print(f'share of all integers: {tot}/{L} = {tot / L:.8f}; uncovered classes: {L - tot}')
print(f'share of primes: {len(cop) - len(unc)}/{len(cop)} = {1 - len(unc) / len(cop):.8f}')
print('uncovered coprime classes:', len(unc), unc[:100])
allunc = [i for i in range(L) if not cov[i]]
print('all uncovered classes:', len(allunc), allunc[:100])

if '--axioms' in sys.argv:
    src = 'import FiveOverN\nopen FiveOverN\n'
    for M, r in thms:
        src += (f'example : ∀ (n : Nat), 2 ≤ n → n % {M} = {r} → Solvable n := mod_{M}_{r}\n'
                f'#print axioms mod_{M}_{r}\n')
    path = os.path.join(here, 'AxiomCheck.lean')
    open(path, 'w').write(src)
    out = subprocess.run(['lake', 'env', 'lean', path], cwd=lean, capture_output=True, text=True)
    text = out.stdout + out.stderr
    bad = [l for l in text.splitlines()
           if not re.fullmatch(r"'FiveOverN\.mod_\d+_\d+' (does not depend on any axioms|depends on axioms: \[[^\]]*\])", l.strip())]
    axioms = set()
    n_ok = 0
    for l in text.splitlines():
        m = re.search(r'depends on axioms: \[([^\]]*)\]', l)
        if m:
            axioms.update(a.strip() for a in m.group(1).split(','))
            n_ok += 1
        elif 'does not depend on any axioms' in l:
            n_ok += 1
    print('lean exit code', out.returncode, '; theorems reported:', n_ok, 'of', len(thms))
    print('axioms used overall:', sorted(axioms))
    print('unexpected output lines:', bad[:20])
    ok = (out.returncode == 0 and n_ok == len(thms) and not bad
          and axioms <= {'propext', 'Classical.choice', 'Quot.sound'})
    print('AXIOM CHECK', 'PASSED' if ok else 'FAILED')
