{"id": "Statement 7", "title": "Anchoring lemma: covers near 1 need S-anchored classes", "rests_on_open": null, "verdict": "pass", "reason": "The CRT witness n ≡ u (mod Q_S), n ≡ 1 (mod Q') is valid and every step of the proof and of Corollary 7a checks in one line; brute force over 4455 small adversarial instances and an enumeration of all 45985 Statement-4 classes with modulus dividing L found no counterexample.", "usd": 1.7228, "seconds": 213, "error": ""}
---
# Referee report: Statement 7 (anchoring lemma), `result.md` lines 308–346

## The statement in my words

Fix a finite set of primes S and split every modulus M as M = M_S · M', its S-part times its S-free part. A class c mod M is S-anchored if c ≡ 1 (mod M').

Let N be S-smooth, N' be S-free, and a an integer. Suppose finitely many residue classes c_i mod M_i, none containing the integer 1, cover every n ≥ 2 with n ≡ a (mod N) and n ≡ 1 (mod N'). Then for every integer u ≡ a (mod N) some class i has all three of:
- c_i ≡ 1 (mod M_i'),
- c_i ≡ u (mod (M_i)_S),
- (M_i)_S > 1.

Corollary 7a specialises to S = {p}, N = p, N' = L' and moduli not divisible by p². Part (i) says a cover forces a class c mod pM' with p ∤ M', c ≡ 1 (mod M'), c ≡ s (mod p). Part (ii) is the converse when M' | L'.

This is a paper proof; no Lean theorem is involved.

## Attempts to break it

1. **Adversarial brute force on the lemma.** For every S ⊆ {2,3,5,7} with |S| ≤ 3, every admissible N, N' ≤ 10, every a, and up to 4 values of u, I took all classes c mod M with M ≤ 10 that avoid 1 and violate at least one of the three bullets. A counterexample exists with moduli ≤ 10 exactly when these classes cover the progression. Result: 4455 tests, 0 covers.
2. **Non-vacuity.** In 1001 of 1291 instances (S, N, N', a) the hypothesis is satisfiable with moduli ≤ 10. For all 22241 pairs (instance, u mod Q_S) the proof's witness n was covered only by classes satisfying all three bullets.
3. **Boundary cases by hand.**
   - m = 0: the hypothesis is false, since the progression is non-empty by CRT.
   - S = ∅: the conclusion is impossible, and the hypothesis is indeed unsatisfiable, since n = 1 + t·lcm(N', M_i) lies in class i only if that class contains 1.
   - M_i = 1: the class contains 1, so it is excluded.
   - a ≡ 1 (mod N): no cover exists, consistent with the lemma.
   - "n ≥ 2" versus all n: immaterial by periodicity.
4. **Corollary 7a and the remark on Statement 5, on real data.** I enumerated every class of the seven families of Statement 4 whose modulus divides L = 6404580, giving 45985 distinct classes.
   - None contains 1, consistent with Statement 6.
   - The residues s mod 23 anchored with cofactor dividing L_0 = 278460 are exactly {2,…,22} \ {4,6}; the missing ones are 0, 1, 4, 6, as the remark claims (0 is handled by `mod_23_0`).
   - Sieving the 64 classes of the table: with moduli dividing L_0 only, the single uncovered residue mod L_0 is 1. Mod L the uncovered residues are 1, 5012281, 5569201, i.e. (1 mod L_0; s = 1, 6, 4).
   - All 19 table classes with 23 | M are anchored and hit 19 distinct residues s.

## The proof, step by step

- Q = lcm(N, N', M_1, …, M_m) = Q_S · Q' with gcd(Q_S, Q') = 1. CRT gives n ≥ 2 with n ≡ u (mod Q_S) and n ≡ 1 (mod Q'). Holds.
- N | Q_S: N | Q and gcd(N, Q') = 1 because N is S-smooth. N' | Q': N' | Q and gcd(N', Q_S) = 1 because N' is S-free. Both hypotheses on N and N' are used exactly here. Holds.
- So n ≡ u ≡ a (mod N), n ≡ 1 (mod N'), n ≥ 2, and the cover hypothesis gives i with n ≡ c_i (mod M_i). Holds.
- M_i' | Q' and (M_i)_S | Q_S by the same coprimality argument, so c_i ≡ n ≡ 1 (mod M_i') and c_i ≡ n ≡ u (mod (M_i)_S). Holds.
- If (M_i)_S = 1 then M_i = M_i' and c_i ≡ 1 (mod M_i), so the class contains 1, which is excluded. Holds.

Every step is justified in one line; the conclusion is the statement as written, for all S, N, N', a, u and all finite families.

**"By Statement 6 this applies to classes of Statement 4."** Each family of Statement 4 is a single full residue class, or empty for Ia when gcd(k, 5XY) > 1. Statement 6, taken as given, says none contains 1. So the hypothesis is met.

**Corollary 7a (i).** S = {p}, N = p (S-smooth), N' = L' (S-free since p ∤ L'), a = u = s. The lemma gives (M_i)_S a power of p greater than 1; p² ∤ M_i forces (M_i)_S = p. Hence M_i = pM_i' with p ∤ M_i', c_i ≡ 1 (mod M_i'), c_i ≡ s (mod p). Holds. The hypothesis s ≢ 1 (mod p) is not needed for (i).

**Corollary 7a (ii).** CRT with gcd(p, M') = 1; M' | L' turns n ≡ 1 (mod L') into n ≡ 1 (mod M'). Holds.

## Remarks (not gaps)

- The closing paragraph "What this says about Statement 5" asserts that s = 4 and s = 6 are not anchored at 23 with cofactor dividing L_0. Nothing in Statement 7 proves this non-existence claim; the write-up supports it only later (Statements 9 and 10 and the boxed list). It is commentary, not part of the lemma, and my independent enumeration in item 4 confirms it.
- In the notation, "anchored at p with cofactor M'" tacitly presupposes c ≡ 1 (mod M'); this is clear from context.

REASON: The CRT witness n ≡ u (mod Q_S), n ≡ 1 (mod Q') is valid and every step of the proof and of Corollary 7a checks in one line; brute force over 4455 small adversarial instances and an enumeration of all 45985 Statement-4 classes with modulus dividing L found no counterexample.
VERDICT: pass
