{"id": "Statement 14c", "title": "B1 classes through P_x with q dividing ef give A1", "rests_on_open": null, "verdict": "pass", "reason": "Each step of the proof checks out by elementary divisibility, the closing parenthetical follows from periodicity of S and Statement 7, the q = 19 consequence is exactly the cited Corollary of 14b, and brute-force searches (42 instances with q ∣ ef, 21 with q ∤ ef) found no counterexample.", "usd": 1.9013, "seconds": 210, "error": ""}
---
**Referee report — Statement 14c (result.md, line 1121)**

**The statement in my words.** q is a prime ≠ 5, 2 ≤ x ≤ q−1, and P_x is the point that is x at q and 1 at every other prime. Let a, e, f ≥ 1 and S = {n ≥ 1 : n ≡ −a (mod 5ef), a ∣ e + nf} (family B1). Let r mod m be a class contained in S with r ≡ x modulo the q-part of m and r ≡ 1 modulo the q-free part m₂. Three claims:
1. If q ∣ ef, then a ∣ e+f, and the A1 class −a mod 5ef of (e, f, (e+f)/a) contains P_x.
2. For q = 19 and x ∈ {2,…,12}∖{9}, such a B1 class has 19 ∤ ef.
3. In that case 19 ∣ a.

**Attempts to refute.** I used that S has period P = 5ef·a, so a class in S through P_x exists iff the residue ρ (x mod q-part of P, 1 mod the rest) lies in S. Proof: pick n ≡ r (mod m), n ≡ ρ (mod P); these are compatible because P_x lies in both classes. Every hit was re-tested from the definition on further members of the class.
- **Claim 1, full box.** q ∈ {2,3,7,11,13,19}, e,f ≤ 30 with q ∣ ef, every a ≤ 3000, every x: 20 hits, 0 violations.
- **Claim 1, wide box.** a restricted only to the progression forced by r ≡ −a (mod 5ef); q = 3, 7, 11, 13, 19, 23 with e,f ≤ 60…130 and a ≤ 2·10⁵…5·10⁵: 42 hits, 0 violations. Each hit has a ∣ e+f, Q ∣ a+x, M′ ∣ a+1, q ∤ a, and Q = q.
- **Claim 2.** For q = 19 (e,f ≤ 130, a ≤ 5·10⁵) hits occur only for x = 9, 14, 15, 17, 18, with 2, 4, 4, 2, 4 triples. These are exactly the A1 triples that `search/check14.py 19 900` finds (1, 2, 2, 1, 2 with e ≤ f), in both orders. Nothing for x ∈ {2,…,12}∖{9}.
- **Claim 3.** q ∤ ef, e,f ≤ 70, a = 5efk − 1 ≤ 4·10⁵: for q = 19 there are 18 hits (x = 8, 9, 12, 14, 15, 17, 18), all with 19 ∣ a, e.g. (a,e,f) = (399,5,16) for x = 8 and (19,1,2) for x = 9. For q = 7 there are 3 hits, all with 7 ∣ a. No hit has q ∤ a.
- **Boundary cases.** q = 2 is vacuous (no x). a = 1 is harmless (t = e+f). The level is ≥ 1 because q ∣ ef and 5ef ∣ m.

**The proof, step by step.**
- "5ef ∣ m and a ∣ mf": subtract the two conditions for n and n+m. Holds. It also gives a ∣ e + rf for any representative r, which the proof uses later.
- "Q ∣ a+x, M′ ∣ a+1": 5ef ∣ m, so Q divides the q-part of m and M′ ∣ m₂; combine with r ≡ −a (mod 5ef). Holds.
- "q ∤ a": Q > 1 since q ∣ ef, and a ≡ −x ≢ 0 (mod q). Holds.
- "No prime p ≠ q divides a, e and f": such p divides 5ef ∣ m, hence m₂, and r ≡ −a ≡ 0 (mod p) contradicts r ≡ 1 (mod p). Holds.
- "pʲ ‖ a ⇒ pʲ ∣ e+f": p ≠ q; p ∣ f would force p ∣ e via a ∣ e + rf, which is excluded. So pʲ ∣ m, hence pʲ ∣ m₂, r ≡ 1 (mod pʲ), and pʲ ∣ e + f. Holds.
- "a ∣ e+f; the A1 class contains P_x": t = (e+f)/a is a positive integer, the A1 letter a equals (e+f)/t, the class is −a mod Q·M′, and −a ≡ x (mod Q), −a ≡ 1 (mod M′). This is exactly the criterion stated before 14b. Holds.
- **Claim 2** is claim 1 plus the Corollary to 14b ("for x ∈ {2,…,12}, x ≠ 9, no A1 class contains P_x"). The citation is implicit in the word "So", but the hypotheses match exactly (an A1 class −a mod 5ef through P_x, q = 19). I take the Corollary as given; it rests on 14b and the computer-assisted Statement 13, which are another referee's job.
- **Claim 3** is given only as a one-line "since otherwise". I could fill it in:
  - Suppose 19 ∤ ef and 19 ∤ a. Then 5ef ∣ m₂, so r ≡ 1 and a ≡ −1 (mod 5ef), hence gcd(a, 5ef) = 1.
  - The two prime-power steps above do not use q ∣ ef, so every pʲ ‖ a divides m₂ and r ≡ 1 (mod a).
  - So r ≡ 1 (mod 5ef·a), and since S has period 5ef·a, 1 ∈ S, against Statement 7.
  - Directly: 5ef ∣ a+1 and a ∣ e+f give 5ef ≤ e+f+1 ≤ 2ef+1, which is impossible.

**Remarks (not gaps).**
- The parenthetical for claim 3 is terse, and the proof text does not return to it, but the argument is complete in a few lines as shown.
- Claim 2 is not self-contained; it is exactly as strong as the Corollary to 14b.
- The statement does not rest on any Lean theorem, so there was nothing to read back there.

**Finding.** Every step of the written proof holds for all positive a, e, f, all primes q ≠ 5 and all x in range, and the searches found no counterexample to any of the three claims.

REASON: Each step of the proof checks out by elementary divisibility, the closing parenthetical follows from periodicity of S and Statement 7, the q = 19 consequence is exactly the cited Corollary of 14b, and brute-force searches (42 instances with q ∣ ef, 21 with q ∤ ef) found no counterexample.
VERDICT: pass
