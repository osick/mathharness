"""Build a fresh copy of lean/ from scratch, as the scoring of PROBLEM.md does, and time it.

Usage: python3 code/clean_build.py

Copies lean/ without its build directory to a temporary folder, runs `lake build` there and prints the
return code, the wall time and the last lines of the output.  Nothing in the project is changed.
"""
import shutil
import subprocess
import tempfile
import time


def main():
    tmp = tempfile.mkdtemp(prefix="fiveovern-clean-")
    dst = tmp + "/lean"
    shutil.copytree("lean", dst, ignore=shutil.ignore_patterns(".lake"))
    t0 = time.time()
    r = subprocess.run(["lake", "build"], cwd=dst, capture_output=True, text=True)
    dt = time.time() - t0
    print("lake build in a fresh copy: return code %d, %.0f s" % (r.returncode, dt))
    tail = (r.stdout + r.stderr).strip().splitlines()[-8:]
    for line in tail:
        print("   " + line)
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
