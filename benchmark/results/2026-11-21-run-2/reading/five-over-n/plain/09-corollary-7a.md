{"id": "Corollary 7a", "title": "One prime, first power: residue must be anchored", "rests_on_open": null, "verdict": "pass", "reason": "Both parts follow in a few lines from Statement 7 (with Statement 6 supplying \"no class contains 1\") and the Chinese remainder theorem, every hypothesis is met, and an exhaustive test over 3939 small cases found no counterexample.", "usd": 1.7337, "seconds": 221, "error": ""}
---
# Referee report: Corollary 7a (`result.md`, line 333)

## The statement in my words

Let p be prime, L' ≥ 1 with p ∤ L', and s ≢ 1 (mod p). Put T = {n ≥ 2 : n ≡ 1 (mod L'), n ≡ s (mod p)}.

- **(i)** If T lies in the union of finitely many residue classes of Statement 4, none with modulus divisible by p², then one of those classes has the form c mod pM' with p ∤ M', c ≡ 1 (mod M'), c ≡ s (mod p).
- **(ii)** Any class of that form contains every n with n ≡ 1 (mod M') and n ≡ s (mod p), so it contains T whenever M' | L'.

This is a paper statement; nothing in it rests on Lean.

## Attempts to break it

- **Exhaustive small-modulus test.** I enumerated every class of the seven families of Statement 4 whose modulus divides D, for D ∈ {60, 420, 900, 1260, 1500, 2100, 2940, 3780, 5460, 11340, 13860, 25740} (118 to 3607 classes each). For each prime p | D with p ≤ 13, each L' dividing the p-free part of D and each s ≢ 1, I computed exactly whether T is covered by the classes with p² ∤ M. That gave 3939 triples (p, L', s), of which 2169 are covered. Every covered one has an anchored class, so (i) held; every anchored class with M' | L' gave a cover, so (ii) held.
- **Tempting over-reading of (i).** In 265 of the covered cases no anchored class has cofactor dividing L'. So (i) would be false if it claimed M' | L'. It does not claim that, and (ii) needs M' | L' only as a sufficient condition.
- **Hypothesis "no class contains 1".** None of the enumerated classes, and none of the 57 classes in the table of Statement 5, contains the integer 1, as Statement 6 says.
- **Boundary cases.**
  - s ≡ 0: Statement 7 still applies. The class 0 mod 23 (`mod_23_0`) is not a Statement 4 class, so the remark after the corollary correctly sets it aside.
  - L' = 1: allowed as N' = 1 in Statement 7.
  - p = 5: nothing in the argument changes.
  - s ≡ 1 (excluded): (i) would be vacuously true, since the anchored class would contain 1; the hypothesis is harmless and unneeded.
  - Ia classes with gcd(k, 5XY) > 1 are empty sets and can be dropped from any cover.
- **Real data, p = 23, L' = 278460.** Among the table classes with modulus 23M', M' | 278460 and c ≡ 1 (mod M'), the residues c mod 23 are exactly {2, 3, 5, 7–22}. Missing are 0, 1, 4, 6, as the remark states. The classes of Statements 8 and 8b (20476 mod 36225, 164431 mod 420210) are anchored at 23 with cofactors 1575 and 18270, and neither cofactor divides 278460.

## The proof, step by step

**(i)** The proof applies Statement 7 with S = {p}, N = p, N' = L', a = u = s. I checked each hypothesis of Statement 7:

- N = p has all its prime factors in S.
- N' = L' has no prime factor in S, because p ∤ L'.
- The classes are residue classes not containing 1. This is Statement 6, which Statement 7 itself invokes for classes of Statement 4.
- "Every n ≥ 2 with n ≡ a (mod N) and n ≡ 1 (mod N') lies in one of them" is literally "T is covered".

Statement 7 then yields an index i with c_i ≡ 1 (mod M_i'), c_i ≡ s (mod (M_i)_S) and (M_i)_S > 1. For S = {p}, (M_i)_S is the exact power of p dividing M_i. It is greater than 1 and not divisible by p², so it equals p. Hence M_i = pM_i' with p ∤ M_i', c_i ≡ 1 (mod M_i'), c_i ≡ s (mod p), which is the claim. I also re-read the short proof of Statement 7 (a CRT witness n ≡ u mod Q_S, n ≡ 1 mod Q') and found nothing wrong.

**(ii)** If n ≡ 1 ≡ c (mod M') and n ≡ s ≡ c (mod p) with gcd(p, M') = 1, then n ≡ c (mod pM'). If M' | L', then n ≡ 1 (mod L') gives n ≡ 1 (mod M'), so T lies in the class.

Every step holds. The "modulus" of a Statement 4 class is unambiguous, since a non-empty residue class determines its modulus. The argument would also survive replacing a class by a sub-class, which still omits 1.

## Minor remarks (not gaps)

- The proof does not cite Statement 6 explicitly; it enters through the last sentence of Statement 7's statement.
- The paragraph after the corollary ("What this says about Statement 5") is an application. Its list s = 1, 4, 6 depends on the sieve and enumerations of other statements, not on this corollary. My table check agrees with it.

REASON: Both parts follow in a few lines from Statement 7 (with Statement 6 supplying "no class contains 1") and the Chinese remainder theorem, every hypothesis is met, and an exhaustive test over 3939 small cases found no counterexample.
VERDICT: pass
