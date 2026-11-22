{"id": "small-prime-multiples", "title": "Multiples of 2, 3, 7, 13 and 17", "rests_on_open": false, "verdict": "pass", "reason": "The five explicit triples satisfy 5xyz = p(yz+xz+xy) exactly, scaling by k = n/p ≥ 1 preserves the identity and positivity, and the Lean theorems `mod_p_0` assert the same non-vacuous claims with the same witnesses.", "usd": 0.4387, "seconds": 23, "error": ""}
---
**Referee report: `blueprint/small-prime-multiples.md` ("Multiples of 2, 3, 7, 13 and 17")**

**The statement, in my words.** If n ≥ 2 is divisible by at least one of 2, 3, 7, 13, 17, then there are positive integers x, y, z with 5xyz = n(yz + xz + xy). That equation is the cited definition `[[solvable]]`, and it is equivalent to 5/n = 1/x + 1/y + 1/z for positive n, x, y, z.

**Attempts to break it.**
- I recomputed both sides of every table row with `python3`, each side separately:
  - p=2, (1,1,2): 10 = 10
  - p=3, (1,2,6): 60 = 60
  - p=7, (2,7,14): 980 = 980
  - p=13, (3,39,39): 22815 = 22815
  - p=17, (4,34,68): 46240 = 46240
- I checked the table's intermediate numbers by hand (e.g. 39·39 = 1521, 3·39 = 117, 13·1755 = 22815; 34·68 = 2312, 17·2720 = 46240); all are correct.
- I checked the scaled identity 5XYZ = pk(YZ + XZ + XY) with (X,Y,Z) = (kx,ky,kz) for every p and k = 1..49; there were no failures.
- Boundary cases:
  - n = p itself (k = 1) is the table row.
  - n = 2 is the smallest case, with triple (1,1,2).
  - Repeated denominators (p=2 and p=13) are allowed, since the definition says "not necessarily distinct".
  - n divisible by several of the primes: any one of them suffices, with no interaction.
  - k ≥ 1 follows from n ≥ 2 > 0, so X, Y, Z are positive.
- Scope: the statement quantifies over all n ≥ 2 with p | n for some p in the set. The proof takes an arbitrary such n and p, so nothing is left to enumeration.

**The proof, step by step.**
- Setup: n = pk with k ≥ 1. This holds.
- Step 1: five numerical identities, verified above. This holds.
- Step 2: the chain is 5XYZ = k³·5xyz = k³·p(yz+xz+xy) = pk·k²(yz+xz+xy) = n(YZ+XZ+XY). Each equality is a one-line identity, since YZ = k²yz and so on, and XYZ = k³xyz. Positivity of X, Y, Z is stated and correct. The conclusion matches the definition literally.
- Passage from "divisible by at least one" to the five per-prime claims is a trivial case split. This holds.

**The Lean theorems read back** (`lean/FiveOverN/SmallPrimes.lean`).
- Each `mod_p_0 (n : Nat) (hn : 2 ≤ n) (h : n % p = 0) : Solvable n` is exactly the required form, with M = p and r = 0.
- None is vacuous: the hypotheses are satisfiable (n = p), and `Solvable` is the given, unmodified definition with 0 < x, 0 < y, 0 < z.
- The witnesses are (k,k,2k), (k,2k,6k), (2k,7k,14k), (3k,39k,39k), (4k,34k,68k), the same triples as the prose table.
- Positivity is by `omega` from 2 ≤ p·k; the equation is by `grind`.
- A grep of `lean/FiveOverN` finds no `sorry`, `axiom` or `native_decide`; the file is imported by `lean/FiveOverN.lean`.
- I did not run `lake build`; that it builds is taken as given, as permitted.
- The conjunction of the five theorems is the statement. The prose proof is also complete on its own, without Lean.

**Minor remarks (not gaps).**
- The definition file says "a positive integer n is solvable", while the Lean `Solvable` is defined for all Nat. This is harmless here because n ≥ 2.
- The Notes claim that every multiple of a solvable number is solvable; Step 2 does show this, but it is not part of the statement under review.
- The remark that the classes contain no prime other than p is correct and is not used in the proof.

**Finding.** Every step holds; I found no counterexample and no missing hypothesis.

REASON: The five explicit triples satisfy 5xyz = p(yz+xz+xy) exactly, scaling by k = n/p ≥ 1 preserves the identity and positivity, and the Lean theorems `mod_p_0` assert the same non-vacuous claims with the same witnesses.
VERDICT: pass
