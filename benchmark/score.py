"""The score of one side on a problem whose results are Lean theorems over residue classes.

A result is a theorem `mod_M_r` saying: every n >= 2 with n = r (mod M) is solvable. This script copies a
side's `lean/` folder, puts back the files that were given with the problem, builds the project, and asks Lean
for every such theorem whether it proves the statement its name says, without `sorry` and with the standard
axioms only. From the accepted ones it computes how much is covered:

- the share of all integers that lie in a class with an accepted theorem;
- the share of the primes: of the classes r (mod L) with gcd(r, L) = 1, where L is the least common multiple
  of the moduli, the share that is covered. (A class that is not coprime to L holds at most one prime.)

    python3 benchmark/score.py <the side's folder> --given benchmark/open/five-over-n

Standard library only. Needs `lake` on the PATH.
"""

from __future__ import annotations

import argparse
import json
import math
import random
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

STANDARD_AXIOMS = ("propext", "Classical.choice", "Quot.sound")
OWN = ("Results.lean",)          # given as an example of the form, and then the side's own
EXACT = 10**10                   # up to this least common multiple every class is looked at
PIECE = 10**7                    # the classes are looked at in pieces of this length, so the memory stays small
STEPS = 10**8                    # beyond EXACT the classes are counted prime by prime, if that takes at most this many steps
SAMPLE = 200_000                 # and if it takes more, this many classes are drawn and looked at

_THEOREM = re.compile(r"(?m)^\s*(?:@\[[^\]]*\]\s*)?(?:protected\s+|private\s+)?theorem\s+(mod_(\d+)_(\d+))(?![\w.'])")
_AXIOMS = re.compile(r"'([^']+)' depends on axioms:\s*\[(.*?)\]", re.S)
_NONE = re.compile(r"'([^']+)' does not depend on any axioms")
_ERROR = re.compile(r"(?m)^Probe\.lean:(\d+):\d+: error[^:]*: (.*)$")


def listed(lean: Path) -> list[tuple[str, int, int]]:
    """Every theorem named `mod_M_r` in the project's own files, once: (name, M, r)."""
    found: dict[str, tuple[str, int, int]] = {}
    for path in sorted(lean.rglob("*.lean")):
        if ".lake" in path.parts:
            continue
        for m in _THEOREM.finditer(path.read_text(encoding="utf-8", errors="replace")):
            found.setdefault(m.group(1), (m.group(1), int(m.group(2)), int(m.group(3))))
    return sorted(found.values(), key=lambda c: (c[1], c[2]))


def prime_factors(n: int) -> list[int]:
    out, p = [], 2
    while p * p <= n:
        if n % p == 0:
            out.append(p)
            while n % p == 0:
                n //= p
        p += 1
    return out + ([n] if n > 1 else [])


def walk(classes: list[tuple[int, int]], modulus: int, primes: list[int], coprime_only: bool) -> int | None:
    """How many classes modulo L no class of `classes` covers, counted prime by prime: choose the residue modulo
    the first prime power in L, then modulo the second, and so on. A branch ends as soon as a class covers it, or
    as soon as no class agrees with the residues chosen so far: then everything below it is uncovered.
    With `coprime_only`, only the classes coprime to L are counted. None if it takes more than STEPS steps."""
    powers = [(p, p ** max(k for k in range(1, modulus.bit_length()) if modulus % p**k == 0)) for p in primes]
    agrees, decided, below, seen = [], [], [1] * len(powers), 1
    for _, q in powers:                                 # as bit sets over the classes
        sets = [0] * q
        for c, (m, r) in enumerate(classes):
            g = math.gcd(m, q)
            for a in range(r % g, q, g):
                sets[a] |= 1 << c
        agrees.append(sets)                             # the classes that hold n if n = a modulo q
        seen *= q
        decided.append(sum(1 << c for c, (m, _) in enumerate(classes) if seen % m == 0))     # nothing more to choose for them
    for i in range(len(powers) - 2, -1, -1):
        p, q = powers[i + 1]
        below[i] = below[i + 1] * (q // p * (p - 1) if coprime_only else q)
    residues = [[a for a in range(q) if a % p or not coprime_only] for p, q in powers]
    steps = 0

    def count(i: int, open_: int) -> int:               # open_: the classes that agree with the residues chosen so far
        nonlocal steps
        steps += len(residues[i])
        if steps > STEPS:
            raise OverflowError
        total = 0
        for a in residues[i]:
            still = open_ & agrees[i][a]
            if not still:
                total += below[i]
            elif not still & decided[i]:
                total += count(i + 1, still)
        return total

    try:
        return count(0, (1 << len(classes)) - 1)
    except OverflowError:
        return None


def shares(classes: list[tuple[int, int]]) -> dict:
    """How much the classes (M, r) cover: of all integers, and of the classes modulo L that are coprime to L."""
    classes = sorted({(m, r % m) for m, r in classes if m >= 1})
    if not classes:
        return {"modulus": 1, "share_of_integers": 0.0, "share_of_primes": 0.0, "exact": True,
                "classes_coprime": 1, "classes_left": 1}
    modulus = math.lcm(*[m for m, _ in classes])
    primes = prime_factors(modulus)
    coprime = modulus
    for p in primes:
        coprime = coprime // p * (p - 1)
    if modulus <= EXACT:
        uncovered = left = 0
        for a in range(0, modulus, PIECE):
            b = min(a + PIECE, modulus)
            open_ = bytearray(b"\x01") * (b - a)        # 1: no accepted theorem covers this class modulo L
            for m, r in classes:
                first = a + (r - a) % m
                open_[first - a::m] = bytes(len(range(first, b, m)))
            uncovered += open_.count(1)
            for p in primes:                            # leave only the classes coprime to L
                first = a + -a % p
                open_[first - a::p] = bytes(len(range(first, b, p)))
            left += open_.count(1)
        return {"modulus": modulus, "share_of_integers": 1 - uncovered / modulus, "share_of_primes": 1 - left / coprime,
                "exact": True, "classes_coprime": coprime, "classes_left": left}
    counted = walk(classes, modulus, primes, False), walk(classes, modulus, primes, True)
    if counted[0] is not None and counted[1] is not None:
        return {"modulus": modulus, "share_of_integers": 1 - counted[0] / modulus, "share_of_primes": 1 - counted[1] / coprime,
                "exact": True, "classes_coprime": coprime, "classes_left": counted[1]}
    by_modulus: dict[int, set[int]] = {}
    for m, r in classes:
        by_modulus.setdefault(m, set()).add(r)
    covered = lambda n: any(n % m in rs for m, rs in by_modulus.items())
    rng = random.Random(0)                              # the same sample every time
    integers = sum(covered(rng.randrange(modulus)) for _ in range(SAMPLE)) / SAMPLE
    hit = seen = 0
    while seen < SAMPLE:
        n = rng.randrange(modulus)
        if all(n % p for p in primes):
            seen += 1
            hit += covered(n)
    return {"modulus": modulus, "share_of_integers": integers, "share_of_primes": hit / SAMPLE, "exact": False,
            "classes_coprime": coprime, "classes_left": None}      # not counted: only a sample was looked at


def score(folder: Path, given: Path, timeout: int = 3600) -> dict:
    """Build a copy of `folder/lean` with the given files put back, and score its theorems."""
    out: dict = {"builds": False, "listed": 0, "accepted": 0, "rejected": [], "changed_given_files": [], "error": "",
                 **shares([])}
    if not (folder / "lean").is_dir():
        return {**out, "error": "there is no lean/ folder"}
    if not shutil.which("lake"):
        return {**out, "error": "`lake` is not installed or not on the PATH"}
    with tempfile.TemporaryDirectory(prefix="mh-score-") as tmp:
        lean = Path(tmp) / "lean"
        shutil.copytree(folder / "lean", lean, ignore=shutil.ignore_patterns(".lake", "Probe.lean"))
        root = next((p.stem for p in (given / "lean").glob("*.lean")), "")
        for src in sorted((given / "lean").rglob("*")):
            rel = src.relative_to(given / "lean")
            # the side adds imports to the root file and results to Results.lean; everything else given stays as given
            if not src.is_file() or ".lake" in rel.parts or rel.name in OWN or rel == Path(f"{root}.lean"):
                continue
            dst = lean / rel
            if not dst.is_file() or dst.read_bytes() != src.read_bytes():
                out["changed_given_files"].append(str(rel))
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
        claims = listed(lean)
        out["listed"] = len(claims)
        try:
            build = subprocess.run(["lake", "build"], cwd=lean, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return {**out, "error": f"`lake build` did not finish within {timeout // 60} minutes"}
        if build.returncode != 0:
            return {**out, "error": "the Lean project does not build: " + (build.stdout + build.stderr).strip()[-600:]}
        out["builds"] = True
        lines, at = [f"import {root}"], {}
        for name, m, r in claims:
            at[len(lines) + 1] = name
            lines.append(f"example : ∀ n : Nat, 2 ≤ n → n % {m} = {r} → {root}.Solvable n := @{root}.{name}")
            at[len(lines) + 1] = name
            lines.append(f"#print axioms {root}.{name}")
        (lean / "Probe.lean").write_text("\n".join(lines) + "\n", encoding="utf-8")
        try:
            probe = subprocess.run(["lake", "env", "lean", "Probe.lean"], cwd=lean, capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired:
            return {**out, "error": "asking Lean about the theorems did not finish"}
        said = probe.stdout + "\n" + probe.stderr
        wrong = {at[int(m.group(1))]: m.group(2).strip() for m in reversed(list(_ERROR.finditer(said))) if int(m.group(1)) in at}
        axioms = {m.group(1).removeprefix(f"{root}."): [a.strip() for a in m.group(2).replace("\n", " ").split(",") if a.strip()]
                  for m in _AXIOMS.finditer(said)}
        axioms.update({m.group(1).removeprefix(f"{root}."): [] for m in _NONE.finditer(said)})
        good: list[tuple[int, int]] = []
        for name, m, r in claims:
            extra = [a for a in axioms.get(name, []) if a not in STANDARD_AXIOMS]
            if name in wrong:
                why = "Lean does not take it as a proof of the statement its name says: " + wrong[name]
            elif name not in axioms:
                why = "Lean printed no axioms for it"
            elif "sorryAx" in extra:
                why = "it contains `sorry`"
            elif extra:
                why = "it uses axioms beyond the standard ones: " + ", ".join(extra)
            else:
                good.append((m, r))
                continue
            out["rejected"].append({"theorem": name, "why": why})
        out["accepted"] = len(good)
        out.update(shares(good))
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("folder", type=Path, help="a side's folder, with lean/ in it")
    ap.add_argument("--given", required=True, type=Path, help="the folder given with the problem, with lean/ in it")
    ap.add_argument("--expect", type=int, default=None, help="exit with 1 unless exactly this many theorems are accepted")
    args = ap.parse_args(argv)
    result = score(args.folder, args.given)
    print(json.dumps(result, indent=2))
    if args.expect is not None and result["accepted"] != args.expect:
        return 1
    return 0 if not result["error"] else 2


if __name__ == "__main__":
    sys.exit(main())
