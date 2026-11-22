{"id": "Statement 15", "title": "q-core residue sets C_k(q) are closed under inversion", "rests_on_open": null, "verdict": "pass", "reason": "Every row of the table follows from periodicity, the normalisation (P0)/(P1), Statement 7 and 4b by short congruence arguments that I re-derived, and an independent brute-force test from the definitions for q = 2, 3, 5, 7, 19 found no counterexample.", "usd": 2.5506, "seconds": 276, "error": ""}
---
**Referee report — Statement 15 (result.md, line 1193)**

**The statement in my words.** Fix a prime q (2 and 5 allowed) and k ≥ 1. C_k(q) is the set of units ρ mod q^k for which some family of Statement 4 (A1, A2, A3, B1, B2, B3, B4, with fixed positive integer letters and set S ⊂ ℤ≥1) and some m₂ prime to q satisfy: every n ≥ 1 with n ≡ ρ (mod q^k), n ≡ 1 (mod m₂) lies in S. Claim: ρ ∈ C_k(q) ⇒ ρ⁻¹ ∈ C_k(q), with the witness for ρ⁻¹ given by a ten-row table.

**Attempts to refute (all from the definition of membership in Statement 4, independent of the proof).**
- I enumerated all seven families in boxes: small letters ≤ 10 (≤ 8 for q = 5, 19), letter a up to 64, 81, 50, 98, 400 for q = 2, 3, 5, 7, 19, and levels k = 1..min(4, K+1), so k > K is included.
- For each (family, letters, ρ) with ρ a core residue, I formed the table image, asserted the middle-column divisibility, and tested that the image contains every n′ ≡ ρ⁻¹ (mod q^k), n′ ≡ 1 (mod P₂′).
- Result: no counterexample and no failed divisibility. All ten rows occurred, e.g. for q = 7: A1 32, B2 32, A2 112, B3 40, A3 40 + 96 (q | a), B4 40 + 128 (q | a), B1 32 + 96 (q | a) pairs.
- For K = 0 I checked that n = 1 is never in S, as the proof's "K ≥ 1" needs.
- Targeted run on row "B4, q | a" for q = 2, 3 (e, w < 40, all admissible a₁, K ≤ 8): 64 pairs, 0 failures.
- A second run looking for a B4 instance with level k₀ < K (q = 2, K ≥ 3, e < 120, w < 400) found none. That branch is therefore untested numerically; for odd q it cannot occur. Its proof is three lines of congruences, which I checked by hand.
- Cited numbers reproduced: the residue sets mod 361 of fibres 2 and 10, and of 7 and 11, are exactly inverse. B4 (107939, 42, 2) contains n ≡ 1 (mod 125580), n ≡ ±7 (mod 361); its partner B4 (107939, 257, 2) contains n ≡ ±258; and 7⁻¹ ≡ 258 (mod 361).
- `search/test15.py 2` runs. Its "closed … in this sample: False" lines are the bounded-box artefact the write-up itself disclaims.

**The proof, step by step.**
- **Periods.** 5ef, 5ewt−1, 5eft, 5afw, 5aef, 5aew are periods of the respective sets. I checked B3 (e shifts by a) and B4 (f shifts by a, and e + nf changes by a multiple of a) directly.
- **(P0).** The three congruences mod P, q^k, m₂ are pairwise compatible exactly as stated (gcds q^{k₀}, gcd(P₂, m₂), 1), so the reduction to "n ≡ ρ mod q^{k₀}, n ≡ 1 mod P₂" holds. K = 0 would put n = 1 in S, contradicting Statement 7.
- **(P1) and the reduction.** The n of (∗) are prime to P. Proving the claim at a level j ≤ k suffices. "One class mod q^K ⇒ k₀ = K" is CRT.
- **A1.** S is the class −a mod 5ef, so −a ≡ 1 (mod M′), ρ ≡ −a (mod q^K), gcd(a, 5ef) = 1. 4b.2 gives B2 (t, e, f) = class −a⁻¹. Holds.
- **B2.** pⁱ ‖ e with p ∤ n forces e | f + t; the condition becomes ns ≡ −1 (mod 5ft). Re-applying (P0) with the period 5ft is legitimate, since (P0) uses only that it is a period. A1 (f, t, e) is admissible (e | f + t) and is the class −s. Holds.
- **A2.** One class −e·t⁻¹ mod m; A2 (t, w, e) has the same m and the inverse class (4b.1). Holds.
- **B3.** a | e(1+5f²w) ⇔ a₁ | e ⇔ n ≡ −a (mod 5fw·a₁). Then a₁ | gcd(n, P) = 1, so a | 1+5f²w, S is the class −a mod 5fw, and a·a′ ≡ 1 (mod 5fw). Holds.
- **A3.** S is the class −a − 5f²w mod 5afw.
  - (i) q ∤ a: a | P₂ gives a | 1+5f²w; reducing mod 5fw gives the class −a; then as B3.
  - (ii) q | a: q ∤ 5fw, 5fw | a+1, a₁ | 1+5f²w, ρ ≡ −5f²w. (5f²w)(5f′²w) = (a+1)² ≡ 1 (mod a). The three congruences for r₀′ mod 5f′w, a₁, q^K are correct, and the moduli are pairwise coprime. Holds.
- **B4.** gcd(a, 5ew) = 1 from (P1); (∗∗) follows from 5ew(e + nf) = 5e²w + n(n + a).
  - (i) a | 1+5e²w, class −a mod 5ew, image B3 (a′, e, w). Holds.
  - (ii) The proof keeps k₀ rather than K, which is the right care here. For n′ ≡ ρ⁻¹ (mod q^{k₀}), an inverse x of n′ mod q^K is ≡ ρ (mod q^{k₀}), so x² ≡ −5e²w and n′² ≡ −5e′²w (mod q^K). Mod a₁ and mod 5e′w are as stated. Holds.
- **B1.**
  - (i) a | e + f, gcd(a, 5ef) = 1, 4b.2 applies with t = (e+f)/a. Holds.
  - (ii) q ∤ 5ef, ρ ≡ −e/f (mod q^K), and n′ ≡ 1 (mod 5ef·a₁), n′ ≡ −f/e (mod q^K) satisfies both conditions of B1 (a, f, e). Holds.

In every row the image has positive integer letters, satisfies the side condition of its family, m₂′ is prime to q, and the level reached is ≤ k. All seven families of the definition are covered; the e↔f and f↔t variants of 4a give the same sets.

**Remarks that are not gaps.**
- In rows B2 and B3 the symbols K, M′ and (∗) are silently redefined for the smaller period.
- The aside "exactly the residues of the q-core classes of 12b" tacitly assumes q ∤ r.
- The level-1 definition of Statement 13 does coincide with C_1(19), with m₂ = m/19.
- Corollary 1 is the complement of the statement. Corollary 2 additionally uses 12b as cited.
- I did not referee 15a or 15b.

REASON: Every row of the table follows from periodicity, the normalisation (P0)/(P1), Statement 7 and 4b by short congruence arguments that I re-derived, and an independent brute-force test from the definitions for q = 2, 3, 5, 7, 19 found no counterexample.
VERDICT: pass
