{"id": "Statement 4b", "title": "Inverse residue classes pair up within families A2, A1/B2, B3", "rests_on_open": null, "verdict": "pass", "reason": "All three parts follow in one or two lines from the congruence conditions of Statement 4 with the stated hypotheses, and exhaustive small-case checks (384, 864 and 3327 parameter triples) and the numerical remark found no discrepancy.", "usd": 1.4892, "seconds": 150, "error": ""}
---
**Referee report — Statement 4b (result.md, lines 209–232)**

**The statement in my words.** With the families of Statement 4, where the n of a family are the n ≥ 1 making the non-fixed letters integers:
1. For e, w, t ≥ 1 and m = 5ewt − 1, the n of A2(e,w,t) are exactly one class r mod m, the n of A2(t,w,e) are exactly one class r′ mod m, and r·r′ ≡ 1 (mod m).
2. For e, f, t ≥ 1 with t ∣ e+f, a = (e+f)/t and gcd(a, 5ef) = 1, the n of A1(e,f,t) are the class −a mod 5ef, and the n of B2 with letters (e′,f′,t′) = (t,e,f) are the class −a⁻¹ mod 5ef.
3. For f, w ≥ 1 and 1 + 5f²w = a·a′, every n ≡ −a and every n ≡ −a′ (mod 5fw) is solvable by B3, and (−a)(−a′) ≡ 1 (mod 5fw).

The paragraph after the proof adds numerical remarks about the ten classes left by Statement 5.

**Attempts to refute (exact integer computation, no failures).**
- **Part 1:** all 384 triples e, t ≤ 8, w ≤ 6. I enumerated n ∈ [1, 3m] by the raw divisibility m ∣ nt+e, not by the claimed class. Each set is exactly one class, r·r′ ≡ 1 holds, and each n gives positive x, y, z with 5xyz = n(yz+xz+xy). Boundary e=w=t=1: m = 4, r = r′ = 3, 9 ≡ 1.
- **Part 2:** all 864 triples e, f ≤ 15 with t ∣ e+f, B2 set enumerated by the raw condition 5tef ∣ n(e+f)+t. In the 555 coprime cases the set is exactly −a⁻¹ mod 5ef. In the 309 non-coprime cases it is empty, so the gcd hypothesis is needed and is present. Boundary a = 1 gives the self-inverse class −1.
- **Part 3:** all 3327 triples (f, w, a) with f, w ≤ 24 and a ∣ 1+5f²w, seven n per class. In each, e and t = e·a′ − f are positive integers, (B) holds and the triple solves 5/n.
- **Does n = 1 (not solvable) ever land in a part-3 class?** No. It would need a = 5fwk − 1 with a ∣ 1+5f²w. But k(1+5f²w) ≡ k+f (mod a), gcd(a,k) = 1 and 0 < k+f < a, so a ∤ 1+5f²w. The smallest n met in the computation was 2.
- **Against the table of Statement 5:** the pairs it lists agree with 4b.
  - A2 mod 9: 4·7 = 28 ≡ 1. A2 mod 14: 9·11 = 99 ≡ 1 and 13² ≡ 1.
  - A1(1,1,1) ↔ B2(1,1,1): 3·2 ≡ 1 (mod 5).
  - A1(1,7,2) ↔ B2(2,1,7): 31·26 ≡ 1 (mod 35).
  - A1(1,17,2) ↔ B2(2,1,17): 76·66 ≡ 1 (mod 85).
  - A1(1,23,6) ↔ B2(6,1,23): 111·86 ≡ 1 (mod 115).
  - B3 with 846 = 9·94: 36·56 ≡ 1 (mod 65). B3 with 1691 = 19·89: 41·111 ≡ 1 (mod 130).
- **Closing remark:** the ten residues mod 121 687 020 are all ≡ 1 (mod 278460) and have exactly the ten listed pairs (mod 19, mod 23). Inversion mod L permutes nine of them as stated. The inverse of (11,6) is (7,4), residue 108 042 481, which is not among the ten and is ≡ 2971 (mod 4370). The n of B1(19,1,46) are exactly 2971 mod 4370, each with a valid solution. The remark is correct.

**The proof, step by step.**
1. m = 5ewt − 1 ≡ −1 mod e and mod t, so gcd(e,m) = gcd(t,m) = 1.
   - The A2 condition "f = (nt+e)/m is an integer" is nt ≡ −e (mod m), i.e. n ≡ −e·t⁻¹: one class.
   - Swapping e and t leaves m unchanged (not said in the proof, but immediate) and gives n′ ≡ −t·e⁻¹.
   - The product is (−e t⁻¹)(−t e⁻¹) = 1. Holds.
2. The A1 side is the definition in Statement 4 (w = (n+a)/(5ef)).
   - B2 with (e′,f′,t′) = (t,e,f) requires 5tef ∣ n(e+f) + t = t(na+1), which is equivalent to 5ef ∣ na+1.
   - Division by t is legitimate because t is a common factor of the modulus and of both terms.
   - With gcd(a,5ef) = 1 this is n ≡ −a⁻¹ (mod 5ef). Holds.
3. a ∣ 1+5f²w and a′ ∣ 1+5f²w, so the second B3 condition a ∣ e(1+5f²w) is automatic.
   - Statement 4 (taken as given, and its B3 line re-derived: t = (e+nf)/a = e·a′ − f > 0) then gives solvability of every n ≥ 1 in the two classes.
   - a·a′ = 1 + 5fw·f ≡ 1 (mod 5fw). Holds.

Every step is justified in a line or two, and the hypotheses used are the ones stated. The statement does not rest on Lean; it uses only Statement 4.

**Minor points, not gaps.**
- "Three of the families come in pairs" is loose: there are three pairings involving four families (A2, A1, B2, B3).
- The A1↔B2 pairing reaches only those B2 classes with e′ ∣ f′+t′. The summary sentence claims the inverse only for classes of A2, A1 (prime to 5ef) and special B3, which is what is proved.
- "All n ≡ −a (mod 5fw)" means n ≥ 1, as in Statement 4; n = 1 never occurs, as shown above.

REASON: All three parts follow in one or two lines from the congruence conditions of Statement 4 with the stated hypotheses, and exhaustive small-case checks (384, 864 and 3327 parameter triples) and the numerical remark found no discrepancy.
VERDICT: pass
