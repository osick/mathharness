{"id": "Statement 18", "title": "Lean-only sieve; all n below 1920538621 solvable", "rests_on_open": null, "verdict": "pass", "reason": "The three Lean theorems literally assert (a), (b), (c) with no extra hypotheses or vacuity; the lists, moduli, counts and bound match the file, and independent recomputation and brute force found no discrepancy.", "usd": 0.9723, "seconds": 64, "error": ""}
---
**Referee report — Statement 18 (`result.md` ≈ line 567)**

**The statement in my words.**
(a) Every n ≥ 2 with n mod 278460 ≠ 1 is solvable (5xyz = n(yz+xz+xy) with x, y, z > 0).
(b) For each of the nine moduli m = 8, 216, …, 281097016200 there is an explicit list `open_m` of 2, 24, 14, 44, 111, 100, 95, 210, 258 residues such that every n ≥ 2 with n mod m not in `open_m` is solvable.
(c) Every n with 2 ≤ n < 1920538621 is solvable.
The proof offered is that all three are Lean theorems in `Stewart.lean` and `Sieve.lean`, plus a prose description of them.

**Reading the Lean theorems back (literal content).**
- (a) `solvable_of_mod_278460_ne_one (n) (hn : 2 ≤ n) (h : n % 278460 ≠ 1) : Solvable n`. This is exactly (a), with no extra hypotheses.
- (b) `sieve_level_m : ∀ n, 2 ≤ n → memB open_m (n % m) = false → Solvable n` exists for all nine m. `memB` is plain Boolean list membership via `Nat.beq`, so this is exactly (b).
- (c) `solvable_below_1920538621 (n) (hn : 2 ≤ n) (h : n < 1920538621) : Solvable n`. This is exactly (c), and it is not vacuous.
- `Solvable` is not redefined or shadowed in either file; it is the given definition from `Solvable.lean`.
- Neither file contains `sorry`, `native_decide`, `axiom`, `macro`, `notation`, `instance`, `attribute`, `unsafe` or `implemented_by`. The only options set are `maxHeartbeats 0` and one linter option. Every finite check is `decide +kernel`.
- I took as given that the project builds with the standard axioms; I did not run `lake build`.

**What I tried in order to break it.**
- Moduli: I recomputed the running products of 8, 27, 25, 49, 11, 13, 17, 19, 23 and they equal the nine stated moduli.
- Lists: I parsed every `open_m` from `Sieve.lean`. The lengths are 2, 24, 14, 44, 111, 100, 95, 210, 258, as stated. No list has duplicates, every entry is below m and coprime to m.
- Bound in (c): the three smallest entries of `open_281097016200` are 1, 1920538621, 3015721801, so the bound is the true second-smallest entry. Since 1920538621 < 281097016200, n mod m = n in that range, as the proof says.
- (a) recomputed independently: `cov278460` has 44 clauses, each modulus divides 278460 = 2²·3²·5·7·13·17, and the 44 `exact mod_M_r` calls match the 44 clauses one for one. Enumerating all 278460 residues in Python, the only uncovered one is 1.
- Boundary cases: n = 1 is excluded by n ≥ 2. n = 278461 is correctly excluded from (a). `sieve_level_1` starts from `open_1 = [0]`, where the hypothesis `memB [0] (n % 1) = false` is impossible, so the base case is empty, as described.
- Direct brute force, independent of the write-up: every n in 2..1500 has a solution (x, y, z); none unsolved.
- Descriptive claims in the proof: the per-level theorem counts are 2, 3, 9, 11, 21, 13, 18, 34, 40 and the `chk` pieces hold at most 32 elements of O. Both match the file.

**The proof, step by step.**
1. `step` (hypotheses i–iii imply the conclusion at modulus mq): I read the Lean proof and the prose.
   - If n mod m is not in O, hypothesis (i) applies.
   - Otherwise put o = n mod m and j = (n mod mq)/m. Then j < q because n mod mq < mq.
   - o + m·j = n mod mq, because (n mod mq) mod m = n mod m.
   - (iii) gives cov(n mod mq) or n mod mq ∈ O'; the latter is excluded, so (ii) applies.
   Every step holds, and the prose matches the Lean term.
2. Chain: each `sieve_level_m` is `step` applied to the previous level, with `cov_m_sound` for (ii) and `chk_m` for (iii). `chk_m` is assembled from kernel-decided pieces by `allO_append`, whose statement is correct. The positivity side conditions are discharged by `decide`.
3. `cov_m_sound`: each clause `r % M = a` is passed to `mod_M_a` through `omega`, which needs M | m. Lean checks this, and I take the `mod_M_r` theorems as given.
4. (c): `below_spec` says that if every entry is 1 or ≥ B, then no x with 2 ≤ x < B is in the list. Its statement and proof are correct. The kernel verifies the premise for B = 1920538621, and `Nat.mod_eq_of_lt` rewrites n mod m to n.
5. (a): the six small classes reduce to n ≡ 1 (mod 20). Then ρ = 20j + 1 with 0 < j < 13923 (13923·20 = 278460), and the kernel check `allBelow278460 13923` covers exactly these j. My Python recomputation agrees.

Every step holds. The prose proof faithfully describes Lean theorems whose literal statements coincide with (a), (b) and (c).

**Remarks (not gaps).**
- The paragraphs after ∎ (agreement with `score3.py`, non-minimality of the lists, the ·29 and ·31 levels) are commentary outside the statement; I did not referee them.
- The lists in (b) are not claimed to be minimal, and the statement does not need that.

REASON: The three Lean theorems literally assert (a), (b), (c) with no extra hypotheses or vacuity; the lists, moduli, counts and bound match the file, and independent recomputation and brute force found no discrepancy.
VERDICT: pass
