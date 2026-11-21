"""Session 4: time and peak memory of the plain sieve score.py (without the Lean part)."""
import os
import resource
import runpy
import sys
import time

t = time.time()
sys.argv = ['score.py']
runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'score.py'), run_name='__main__')
print(f'elapsed {time.time() - t:.1f} s, peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6:.2f} GB')
