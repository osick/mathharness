{"id": "Statement 9", "title": "Cofactor bounds for anchored classes in five families", "rests_on_open": null, "verdict": "pass", "reason": "All four bounds follow from exact identities and elementary inequalities that I verified line by line, and enumeration of several hundred thousand anchored classes found no violation; the only blemish is an unqualified summary sentence that is nevertheless true.", "usd": 2.1083, "seconds": 248, "error": ""}
---
**Referee report — Statement 9 (cofactor bounds for anchored classes, families IIa, IIc, Ia, Ib, Id)**

**The statement in my words.** Take a residue class c mod PM′ produced by one of the families of Statement 4, with P ≥ 2, gcd(P, M′) = 1 and c ≡ 1 (mod M′). Then the cofactor M′ is bounded in terms of P alone:
- (a) IIc: M′ | Y+h and M′ ≤ (2P+2)²/5 + 1.
- (b) IIa or Ia, with 5 ∤ P: M′ ≤ (5/4)P² + (5/2)P.
- (c) Ib: M′ ≤ 2P² + 2.
- (d) Id, with 5 ∤ P: M′ = AB with B ≤ (4/5)P² + (9/5)P and A ≤ 4PB.

Consequently, for fixed P there are finitely many such classes and they can be listed by a finite search. The statement does not rest on Lean; it is a paper proof.

**Attempts to break it (independent `python3 -c` enumerations, exact arithmetic).** For every class and every coprime splitting of its modulus as P·M′ with P ≥ 2 and c ≡ 1 (mod M′), I compared M′ with the bound:
- (a) IIc, all (w, Y, h) with modulus ≤ 6000: 46 848 anchored instances, 0 violations; M′ | Y+h held every time. Largest M′/bound was 0.25 (P = 19, M′ = 81, bound 321).
- (b) IIa and Ia, all (Y, Z, h, k) with modulus ≤ 4000: 5009 and 3712 instances with 5 ∤ P, 0 violations, largest ratio 0.27 (P = 3, M′ = 5). The roughly 74 000 instances with 5 | P, which are not claimed, also showed no violation.
- (c) Ib, all (w, X, d) with modulus ≤ 30 000: 747 231 instances, 0 violations. The bound is attained with equality, e.g. P = 3, M′ = 20 (w = 2, X = 6, d = k = 19).
- (d) Id, all (X, h, c, w₀) with modulus ≤ 40 000, using the A, B of the proof: 48 935 instances with 5 ∤ P, 0 violations. Largest B/bound was 0.35 and largest A/(4PB) was 0.31. The 401 824 instances with 5 | P also showed no violation.
- The example after the proof checks by hand: P = 23, w = 106, X = 46, d = k = 1059, with 1059² = 1 121 481 = 1 + 530·46², and M′ = 1060 = 2·23² + 2.
- The values 461, 718, 1060 for P = 23 are correct.
- I re-implemented the Id search for P = 23 without the folder's `reach.py`. It gives exactly 16 classes, largest modulus 2 101 050 = 23·91350, residues {2, 3, 8, 9, 11, 12, 13, 16, 17, 18, 19, 21, 22}, and 13 with modulus ≤ 10⁵, as the write-up says. My brute force to 40 000 finds exactly the 11 of them in that range.

**The proof, step by step.**
- **(a)** PM′ + 1 = 5wYh and 5wY² + 1 ≡ 0 (mod M′) give 5wY(Y+h) ≡ 0. Since 5wYh ≡ 1 (mod PM′), 5wY is a unit, so M′ | Y+h. With Y+h = aM′ and m = min(Y, h), the other one is ≥ aM′/2, so 5wma ≤ 2P + 2/M′ ≤ 2P+2. The identity M′(5wma − P) = 5wm² + 1 is exact, so M′ ≤ 5wm² + 1 ≤ (2P+2)m + 1 ≤ (2P+2)²/5 + 1. Holds.
- **(b)** In both families k ≡ −1 (mod M′); for Ia this comes from ck ≡ −1 and c ≡ 1. Since 5 | PM′ and 5 ∤ P, M′ ≥ 5 and k = aM′ − 1 ≥ (4/5)aM′. With Y ≤ Z, Z ≥ hk/2 gives Yha ≤ P/2. The identity M′(5Yha − P) = 5Y(Y+h) is exact, so M′ ≤ 5Y² + 5Yh ≤ (5/4)P² + (5/2)P. Holds.
- **(c)** d ≡ −1 and dk ≡ 1 give k ≡ −1 (mod M′). Expanding (aM′−1)(bM′−1) = 1 + PM′X gives abM′ = PX + a + b, then X(5wab − P²) = P(a+b). So D ≥ 1 and M′ = (1/a + 1/b)(P²/D + 1) ≤ 2(P²+1). Holds, with no condition on 5.
- **(d)** Splitting: for a prime q | M′ with q | c, q ∤ 5X because gcd(c, 5w₀X) = 1, and q ∤ h because the class is ≡ 1 mod q. Hence v_q(M′) ≤ v_q(c) for such q and v_q(M′) ≤ v_q(5Xh) otherwise, so A, B, P₁, P₂ exist as claimed. Modulo A: c ≡ −1, so BP₂ + 1 = As with s ≥ 1. Modulo B: 5w₀X(X+h) ≡ 0 with 5w₀X a unit, so X + h = Bt with t ≥ 1. The chain (5/2)mBt ≤ 5Xh = AP₁ ≤ BP + P₁ ≤ 2BP uses A ≤ As and P₁ ≤ P ≤ BP. The identity (5mts − P)(Bt − m) = Pm + P₁t is exact. Then B ≤ P₁ + (P+1)m/t ≤ (4/5)P² + (9/5)P uses m/t ≤ mt ≤ (4/5)P, and A = 5m(Bt−m)/P₁ ≤ 5mtB ≤ 4PB. Holds.

Every step holds; I found no first failing step.

**Remarks that do not affect the verdict.**
1. The hypothesis 5 ∤ P in (d) is never used in its proof; it is superfluous and harmless.
2. The closing sentence "for a fixed base P … only finitely many" is unqualified, but for IIa/Ia it follows from (b) only when 5 ∤ P. The sentence is still true for 5 | P: if M′ ≥ 2 then k ≥ aM′/2, so Yha ≤ (4/5)P, and the same identity bounds M′. The write-up itself records this restriction at Statement 11 ("Statement 9 (b), (d) needed 5 ∤ P"). I count it as loose wording, not a missing hypothesis.
3. The remark that bound (c) is attained for P = 13, 17, 23 is true but not exhaustive: it is also attained at P = 3 (M′ = 20) and P = 7 (M′ = 100). The remark does not claim to be exhaustive.
4. In (d) "w₀ ≥ 1" is a harmless normalisation, since only w₀ mod c matters.
5. I did not run `work/check_bounds.py` or `work/solve_id.py` themselves; I read `solve_id.py` (its search region contains the proved one) and replaced both by my own enumerations above.

REASON: All four bounds follow from exact identities and elementary inequalities that I verified line by line, and enumeration of several hundred thousand anchored classes found no violation; the only blemish is an unqualified summary sentence that is nevertheless true.
VERDICT: pass
