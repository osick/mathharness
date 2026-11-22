{"id": "Statement 10", "title": "IIb, Ic anchored at a prime; complete list for 23", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the paper proof checks by hand, the script's search region matches the statement exactly, and an independent definition-only enumeration to modulus 10⁹ reproduces the 37 + 42 classes and the uniqueness at residues 4 and 6.", "usd": 3.1308, "seconds": 404, "error": ""}
---
**Referee report: Statement 10 (IIb and Ic anchored at a prime; complete list for 23)**

**The statement in my words.** Take a prime p ≠ 5 and a class of family IIb (−k−5wY² mod 5wYk) or Ic (5whX₀−c₀ mod 5whc₀, c₀ | 1+5wX₀²) whose modulus is pM′ with p ∤ M′ and which is ≡ 1 mod M′. Write Y for h and K for k or c₀.
- (a) There are positive integers A, B, s, t, e and P₁P₂ = p with M′ = AB, 5wY = AP₁, K = BP₂, As = BP₂+1, Bt = 1+5wY², Ae = t+P₂.
- (b) D = 5weY−p satisfies D ≥ 1, sD = P₁(e+pY), and D divides both P₁(5we²+p²) and P₁p(1+5wY²).
- (c) One of (R1) 5wY ≤ P₁, (R2) 5we ≤ P₁p, (R3) (5wY−P₁)(5we−P₁p) ≤ p(5w+P₁²) holds, so only finitely many (w, Y, e) occur.
- (d) Computer-assisted, p = 23: exactly 37 IIb and 42 Ic anchored classes, largest modulus 697 804 245.
- (e) With Statement 9: every residue 2..22 is anchored at 23 (23 ‖ M); residue 6 only by the class of Statement 8 (modulus 36225), residue 4 only by that of Statement 8b (modulus 420210).

No Lean theorem is claimed for this statement; the write-up says the box is not formalised, so there is nothing to read back.

**Attempts to refute.**
1. *Structure (a)–(c) on small cases.* I enumerated from the definition every IIb and Ic class with modulus ≤ 20000 and p ‖ M, for p = 2, 3, 5, 7, 11, 13, 17, 19, 23, 29. For each anchored one I built A and B as in the proof and tested every relation in (a), (b), (c). Anchored classes found (IIb, Ic): 0/0, 2/2, 26/26, 7/8, 8/4, 20/11, 16/8, 21/16, 16/18, 17/21. No violation.
2. *The write-up's script.* `work/solve_iib_ic.py 23 100000` prints 37 IIb, 42 Ic, largest modulus 697804245, and agreement with brute force ≤ 10⁵ (23 and 27 classes), as claimed.
3. *Own re-implementation of the targeted search.* Different loop structure, B recovered from t | 1+5wY² rather than from s: 9865 candidates (P₁, w, Y, e), again 37 and 42, same maximum.
4. *Definition-only brute force to modulus 10⁹.* This uses none of e, D, R1–R3, only the trivial consequence K ≡ −1 mod 5wY (or mod 5wY/23). It tested 13 418 763 triples (w, Y, K), plus all roots X₀ for Ic. The result is exactly the same 37 + 42 pairs (M, c), so the targeted list has no omission below 10⁹ and nothing spurious.
5. *The box, other families.* My own enumeration of IIa, Ia, IIc, Ib up to modulus 24380 (the Statement 9 bound) finds no class at residue 4 or 6. Largest anchored moduli are 1725, 1725, 1449, 24380, so the bound is attained by Ib. A definition-only enumeration of Id up to 4.6·10⁸ (above the Statement 9(d) bound, about 4.57·10⁸) gives 16 classes, largest modulus 2 101 050, residues {2,3,8,9,11,12,13,16,17,18,19,21,22}: no 4, no 6.
6. *Residues.* IIb covers 2..22 except 4 and 6. Ic contains exactly one class at residue 6, (36225, 20476) with parameters (1,5,1449,877), and one at residue 4, (420210, 164431) with (1,58,1449,572). By hand: 20476 = 13·1575+1 = 890·23+6, and 164431 = 9·18270+1 = 7149·23+4.

I could not break it.

**The proof, step by step.**
- *Splitting, IIb.* Anchoring is M′ | k+5wY²+1. A prime q | M′ with q | k divides 5wY²+1, so q ∤ 5wY and the whole q-part of M′ divides k. Otherwise the q-part divides 5wY. So M′ = AB with B | k, A | 5wY, gcd(A,B) = 1, and P₁P₂ = 5wYk/M′ = p. Holds.
- *Splitting, Ic.* gcd(c₀, 5wX₀) = 1. If q | M′ and q | c₀, then q ∤ 5w, and q ∤ h because otherwise the class is ≡ 0 and not ≡ 1 mod q. Same splitting. Holds.
- *Mod A.* IIb: k+1 ≡ 0. Ic: −c₀ ≡ 1. So As = BP₂+1 with s ≥ 1. Holds.
- *Mod B.* IIb: 1+5wY² ≡ 0. Ic: 5wX₀h ≡ 1 and 5wX₀·X₀ ≡ −1 with 5wX₀ invertible, so X₀ ≡ −h and 1+5wh² ≡ 0. So Bt = 1+5wY² with t ≥ 1. Holds.
- *e.* (As−1)t = P₂Bt = P₂ + ApY gives A(st−pY) = t+P₂ > 0, so e = st−pY ≥ 1 and Ae = t+P₂. Holds.
- *D.* s(Ae−P₂) = st = pY+e; multiplying by P₁ gives s(5weY−p) = P₁(e+pY) > 0, so D ≥ 1. Holds.
- *Divisibilities.* 5we·P₁(e+pY) = P₁(5we²+p²) + P₁pD and 5wY·P₁(e+pY) = P₁p(1+5wY²) + P₁D; both expansions checked. Holds.
- *R3.* D ≤ sD gives 5weY − P₁e − P₁pY ≤ p, and (5wY−P₁)(5we−P₁p) = 5w(5weY−P₁e−P₁pY) + P₁²p ≤ p(5w+P₁²). Holds.
- *Finiteness.* R1 and R2: two variables are bounded and D divides a fixed positive number, which fixes the third. R3: both factors are ≥ 1, so each is ≤ p(5w+P₁²); with Y, e ≥ 1 and 5w > P₁p one gets x² ≤ x(P₁+P₁p+p) for x = 5w, so w is bounded. Holds.
- *Script against statement.* The R1, R2, R3 loop bounds are the exact integer forms of the three regions, with w ≤ (P₁+P₁p+p)/5 + 1. `reach.small_divisors` returns all divisors despite its name. Every filter applied afterwards (D ≥ 1, D | P₁(e+pY), P₁ | 5wY, p ∤ A, t ≥ 1, P₂ | As−1, p ∤ B) is a necessary condition from the statement. The anchoring test is direct, and for Ic all roots X₀ in 1..c₀ are tried. So the enumeration covers everything the statement quantifies over for p = 23.
- *Box and the Corollary 7a consequence.* These follow from (d), Statement 9 (taken as given, 5 ∤ 23) and the Id list; the conclusions 1575 | L′ and 18270 | L′ are immediate from uniqueness.

Every step holds.

**Remarks, not gaps.**
- The hypotheses p ≠ 5 and p ∤ M′ are never used in the algebra of (a)–(c); they are harmless.
- "(w, Y, e) determines A, s, t, B, K" should read (P₁, w, Y, e); P₁ ∈ {1, p}, so finiteness is unaffected.
- For Ic the class also depends on the root X₀ (finitely many); the script handles this, the sentence does not say it.
- The box depends on Statement 9 and its Id list, as the write-up states; my item 5 agrees with both.

REASON: Every step of the paper proof checks by hand, the script's search region matches the statement exactly, and an independent definition-only enumeration to modulus 10⁹ reproduces the 37 + 42 classes and the uniqueness at residues 4 and 6.
VERDICT: pass
