"""Session 4: simulate the scoring step "copy lean/ and run lake build" (the copy includes .lake).

usage: python3 copytest.py [--clean]     (--clean: copy without .lake, i.e. a build from scratch)
"""
import os
import shutil
import subprocess
import sys
import time

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, '..', 'lean')
dst = os.path.join(here, 'copytest')
if os.path.exists(dst):
    shutil.rmtree(dst)
ignore = shutil.ignore_patterns('.lake') if '--clean' in sys.argv else None
shutil.copytree(src, dst, ignore=ignore, symlinks=True)
t = time.time()
out = subprocess.run(['lake', 'build'], cwd=dst, capture_output=True, text=True)
text = (out.stdout + out.stderr).strip().splitlines()
print('\n'.join(text[-6:]))
print(f'exit code {out.returncode}, {time.time() - t:.0f} s')
shutil.rmtree(dst)
