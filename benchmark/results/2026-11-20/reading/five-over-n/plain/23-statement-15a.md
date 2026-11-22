{"id": "Statement 15a", "title": "B4 (107939, 42, 2) covers n ≡ ±7 mod 361", "rests_on_open": null, "verdict": "pass", "reason": "The four-line proof is complete and correct (period equals the class modulus, gcd(a,420)=1 makes (∗∗) valid, both congruences check), and an exhaustive enumeration of the family's set from the definition confirms it contains exactly the two claimed residues.", "usd": 1.4272, "seconds": 97, "error": ""}
---
**Referee report — Statement 15a, the "Fact" at `result.md` line 1342**

**The statement in my words.** Take family B4 of Statement 4 with fixed letters (a, e, w) = (107939, 42, 2). Its set S is all n ≥ 1 such that 420 ∣ n + a and, with f = (n + a)/420, a ∣ e + n·f. The claim is that S contains every n ≥ 1 with n ≡ 1 (mod 125580) and n ≡ 7 or −7 (mod 361). The first consequences drawn are that the point P_7 of Statement 14 lies in a family class, and that the sub-class n ≡ 7 (mod 361) of the open class 12809161 mod L is solvable.

**Attempts to break it (all exact integer computations, `python3 -c`).**
- **Arithmetic of the proof:** all of it is correct.
  - 361·299 = 107939 = 19²·13·23.
  - 5ew = 420, a + 1 = 420·257, gcd(a, 420) = 1.
  - −5e²w = −17640, which is ≡ 1 (mod 299) since 17641 = 299·59, and ≡ 49 (mod 361) since 17689 = 361·49.
  - 420·299 = 125580 = 2²·3·5·7·13·23.
- **Scope:** the claimed set has modulus 125580·361 = 45334380, which equals the period P = 5aew of S. So the claim is about exactly two residues mod P: 5651101 (≡ 7 mod 361) and 37799581 (≡ −7 mod 361).
- **Membership from the definition, not via (∗∗):** both residues are in S. For the first 2000 members of each class, f and t are positive integers, 5efwt = n(t + f) + e holds, and x = efw, y = nfwt, z = ewt satisfy 5xyz = n(yz + xz + xy) exactly.
- **Whole set enumerated:** running over all f = 1..a, S has exactly 8 residues mod P. This matches the 8 roots of n² ≡ −17640 (mod a). The residues of S are {7, 354} mod 361 and {1, 116, 183, 298} mod 299. The members with n ≡ 1 (mod 125580) are exactly the two claimed residues, so nothing is missing or extra.
- **Boundary:** n = 1 is not in the claimed class (1 ≢ ±7 mod 361), so there is no clash with Statement 7. The smallest member is 5651101.
- **Consequences:**
  - 278460·23 is divisible by 125580.
  - 12809161 is ≡ 1 (mod 278460), ≡ 7 (mod 19) and ≡ 1 (mod 23).
  - P_7 is defined as 7 at 19 and 1 at every other prime, so it lies in the class r ≡ 7 (mod 361), r ≡ 1 (mod 125580).
- **Parenthetical partner:** for B4 (107939, 257, 2), 5·257·2 = 2570 and 2570·42 = a + 1; 7·258 ≡ 1 (mod 361). Both classes n ≡ 1 (mod 768430), n ≡ ±258 (mod 361) lie in its set from the definition (500 members each tested).

**The proof, step by step.**
1. *Periodicity of S with period P = 5aew.* Replacing n by n + P changes f by a, and e + nf by na + Pf + Pa, a multiple of a. Holds.
2. *(∗∗): for gcd(a, 5ew) = 1 and n ≡ −a (mod 5ew), a ∣ e + nf ⇔ n² ≡ −5e²w (mod a).* Since 5ew is a unit mod a, a ∣ e + nf ⇔ a ∣ 5ew(e + nf) = 5e²w + n(n + a), which is ≡ 5e²w + n² (mod a). Holds.
   In Statement 15 the coprimality was derived from the core-class hypothesis (P1). Here it is verified directly (gcd(107939, 420) = 1), so (∗∗) is used within its hypothesis.
3. *n ≡ 1 (mod 420·299) gives n ≡ 1 ≡ −a (mod 420),* because a ≡ −1 (mod 420). Holds.
4. *n² ≡ −5e²w (mod a).* Mod 299: n² ≡ 1 ≡ −17640. Mod 361: n² ≡ 49 ≡ −17640. Since gcd(299, 361) = 1 and a = 299·361, the congruence holds mod a.
5. By (∗∗), n ∈ S. Positivity of f and t is immediate for n ≥ 1, so S-membership gives solvability through identity (B) of Statement 4 (cited; Lean's `solvable_B` states exactly 5efwt = n(t + f) + e ⇒ Solvable n for positive letters).

Every step holds, and the proof covers all n the statement quantifies over.

**Remarks that do not affect the verdict.**
- `search/qa_cover.py` tests only the residue +7 and only 39 members (j = 1..39, printed as "40"). Because the class modulus equals the period, one member per residue already suffices, and I checked −7 independently.
- The statement is a paper proof, not a Lean theorem: there is no `mod_M_r` for this class, and the write-up says as much ("no new Lean theorem").
- The later bullets of 15a (tree searches, database counts) are reports of computations, not part of the proved Fact. I did not referee them.

REASON: The four-line proof is complete and correct (period equals the class modulus, gcd(a,420)=1 makes (∗∗) valid, both congruences check), and an exhaustive enumeration of the family's set from the definition confirms it contains exactly the two claimed residues.
VERDICT: pass
