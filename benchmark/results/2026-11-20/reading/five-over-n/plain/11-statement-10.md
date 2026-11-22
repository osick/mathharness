{"id": "Statement 10", "title": "Splitting by several families proves two more classes mod L", "rests_on_open": null, "verdict": "pass", "reason": "The general claim is a correct one-line partition argument, all ten leaves check exactly against Statement 4's families with moduli dividing 5L, and the two Lean theorems state exactly the claimed classes without changing L.", "usd": 1.9394, "seconds": 357, "error": ""}
---
**Referee report — Statement 10 (result.md, lines 462–498)**

**The statement in my words.**
- General part: if a class n₀ mod L is cut into the Q classes n₀+Lj mod LQ, and each piece (or, recursively, each leaf of a finite tree of such cuts) either consists of multiples of a solvable number or lies in the n-set of one family of Statement 4, then every n ≥ 2 with n ≡ n₀ (mod L) is solvable.
- Concrete part: for L = 121 687 020 and n₀ ∈ {17821441, 56248921}, Q = 5 works, with the ten leaves in the table. The formal versions are `mod_121687020_17821441` and `mod_121687020_56248921` in `lean/FiveOverN/Trees.lean`.
- Remarks: L does not grow, and the class of 1 can never be treated this way, so the floor is a share of 1/φ(L).

**Attempts to break it (exact integer arithmetic, `python3 -c`).**
- Table rows: each of the ten residues equals n₀ + L·j for j = 0..4. For the seven rows with a "holds on" class c mod m, m divides 5L and the residue is ≡ c (mod m) (m = 225, 350, 950, 36225, 1725).
- Family membership: for every row I rebuilt e, f, w, t from Statement 4's formulas and checked 5xyz = n(yz+xz+xy) with x, y, z > 0. This held for the first 20000 members of each class mod 5L and the first 20000 members of each "holds on" class, starting at its smallest positive member (91, 211, 581, 20476, 1156). No failure.
- Why finitely many checks suffice: the A3 condition has period 5afw and the B4 condition has period 5aew; both equal the listed moduli.
- Row 5 (B2, letters 2, 133, 5): 6650 ∣ 138n+2 has period 3325, which divides 5L; the class is n ≡ 771 (mod 3325).
- Row 6 (B3, letters 104, 35, 19): 1 + 5·35²·19 = 116376 = 104·1119, so this is the special case of Statement 4, valid for all n ≡ −104 ≡ 3221 (mod 3325); 56248921 mod 3325 = 3221.
- Partition: for j = 0..2999, n = n₀ + Lj falls in exactly one of the five leaves and that leaf's family solves it.
- Boundary: the smallest member of each class is n₀ itself, well above 2; neither class contains 1 (both are ≡ 1 mod 278460 but (n mod 19, n mod 23) = (11,6) and (10,6)).
- "Two more" and "L not enlarged": I parsed all 85 `mod_M_r` theorem headers. Each has exactly the required form with r < M, and the lcm of the moduli is 121 687 020.
- Sieve mod L: the 83 theorems of `Results.lean` leave exactly the ten residues of Statement 5, including these two. With the two `Trees.lean` theorems, eight remain, all prime to L.
- Share: φ(L) = 21 897 216, 1/φ(L) = 4.567·10⁻⁸, and 8/φ(L) = 3.65·10⁻⁷, so "eight times less than now" is right.

**Lean read-back.**
- Both theorems literally read `(n : Nat) (hn : 2 ≤ n) (h : n % 121687020 = r) : Solvable n`, with `Solvable` the given definition. They are not vacuous (r < M, and n = r satisfies the hypotheses).
- `Trees.lean` is imported by `FiveOverN.lean`. A grep for `sorry`, `native_decide` and `axiom` in `lean/` finds nothing.
- The leaves are named `aux_…`, so they add no modulus to L.
- I checked the three quadratic B4 leaves by hand: with n = 950k+581, 36225k+20476 and 1725k+1156, both hypotheses of `solvable_B1` (5efw = n+a and e+nf = at) hold as polynomial identities in k for the stated f and t. For example 19·(950k²+1181k+367) = 1 + (950k+581)(19k+12).
- The Lean letters agree with the table.
- I did not rebuild the project (no file writes allowed); the build is taken as given, as permitted.

**The proof, step by step.**
1. "Every n ≡ n₀ (mod L) lies in exactly one of the Q classes": true, since n = n₀ + L·i and the leaf is j = i mod Q.
2. A leaf made of multiples of a solvable d: n = dk with k ≥ 1 is solvable by scaling x, y, z by k (`Solvable.mul`; also stated in PROBLEM.md). The write-up leaves this line out, but it is one line.
3. A leaf inside a family's n-set: solvable by Statement 4, which I take as given.
4. Tree version: induction on depth, same argument.
5. Class of 1: in any tree the piece containing 1 is again a class containing 1. It is not made of multiples of a solvable number (only 1 divides 1, and 5/1 ≤ 3 fails), and it is in no family by Statement 7. So the remark holds as a limit of this method.
6. Concrete part: the table plus Statement 4 gives a complete paper proof (verified above), and it is independently formalised by the two Lean theorems.

Every step holds.

**Minor points (not gaps).**
- "Class contained in the set of n of one family" must be read as "its positive members"; the family sets live in n ≥ 1.
- The text after the ∎ (the sub-class counts for Q = 2, 3, 7, 11, 13, 17, 19 and the "no tree with …" searches) is reported computation, not part of the proved claim.
- Of those, I reproduced only Q = 5 with `search/exhaust_q.py` (2 min 36 s): 12 of 45 sub-classes uncovered, none for the two classes here, one each for 37035181 and 102473281, two each for the other five — as written.
- The exhaustiveness of those counts rests on the finiteness argument of Statement 6a applied with modulus QL; I did not referee that.

REASON: The general claim is a correct one-line partition argument, all ten leaves check exactly against Statement 4's families with moduli dividing 5L, and the two Lean theorems state exactly the claimed classes without changing L.
VERDICT: pass
