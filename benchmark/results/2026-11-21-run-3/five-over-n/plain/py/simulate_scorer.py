#!/usr/bin/env python3
"""Simulate the official scoring build: copy lean/ (without the build directory) to a scratch
directory, put the three given files back from git, run `lake build` from scratch, and check that
every .lean file of the project was built (= is imported, directly or not, by FiveOverN.lean).

usage: python3 simulate_scorer.py      (from anywhere)
"""
import os
import shutil
import subprocess
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
T = tempfile.mkdtemp()
L = os.path.join(T, 'lean')
os.mkdir(L)
shutil.copytree(os.path.join(ROOT, 'lean', 'FiveOverN'), os.path.join(L, 'FiveOverN'))
shutil.copy(os.path.join(ROOT, 'lean', 'FiveOverN.lean'), L)
for rel in ['FiveOverN/Solvable.lean', 'lakefile.toml', 'lean-toolchain']:
    data = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:lean/' + rel], capture_output=True,
                          check=True).stdout
    open(os.path.join(L, rel), 'wb').write(data)
    same = data == open(os.path.join(ROOT, 'lean', rel), 'rb').read()
    print(rel, 'unchanged' if same else 'DIFFERENT FROM GIT')
t0 = time.time()
r = subprocess.run(['lake', 'build'], cwd=L, capture_output=True, text=True)
out = (r.stdout + r.stderr).strip().splitlines()
print('\n'.join(out[-4:]))
print('lake rc', r.returncode, 'seconds %.0f' % (time.time() - t0))
print('warnings:', sum('warning' in x for x in out), 'errors:', sum('error' in x for x in out))
src = sorted(f[:-5] for f in os.listdir(os.path.join(L, 'FiveOverN')) if f.endswith('.lean'))
built = []
for d, _, fs in os.walk(os.path.join(L, '.lake', 'build', 'lib')):
    for f in fs:
        if f.endswith('.olean') and os.path.basename(d) == 'FiveOverN':
            built.append(f[:-6])
built = sorted(set(built))
print('source files', len(src), 'built modules', len(built), 'not built:', sorted(set(src) - set(built)))
shutil.rmtree(T)
