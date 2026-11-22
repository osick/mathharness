{"id": "Statement 4a", "title": "The seven families are the only polynomial families", "rests_on_open": null, "verdict": "pass", "reason": "Every step of the degree argument checks by hand, the two exclusions (c > t+f with gcd(r,m)=1, and X² + 5e²w having no linear factor) are correct, and an exhaustive hunt over 1506 coprime classes found only the seven shapes.", "usd": 2.1706, "seconds": 269, "error": ""}
---
**Referee report — Statement 4a (result.md, lines 159–207)**

**The statement in my words.** Take a residue class C = {n ≥ 1, n ≡ r mod m} with gcd(r, m) = 1 and four polynomials e, f, w, t ∈ ℚ[X]. Suppose that at every sufficiently large n ∈ C they take positive integer values satisfying (A) 5efwt = nt + e + f. Then, up to swapping e and f, the four polynomials are exactly the formulas of family A1, A2 or A3 of Statement 4, with positive integer fixed letters. The same holds for (B) 5efwt = n(t+f) + e with B1–B4, up to swapping f and t. The only thing cited is the definition of the seven families in Statement 4; no Lean theorem is involved.

**Attempts to break it.**
- **Family hunt, coprime classes.** For each class I listed every positive solution (e, f, w, t) of (A) and of (B) at 9 consecutive members, then kept every sequence whose third differences vanish in all four letters (so any family of degree ≤ 2). Each survivor was tested against the seven shapes, including the allowed swaps.
  - All 1494 coprime classes with m ≤ 70 (n up to 839): 4530 families found (A1 399, A2 688, A3 516, B1 516, B2 399, B3 1470, B4 542), none outside the seven shapes.
  - Twelve classes with large modulus (1190, 4370, 950, 1725, …; n up to 42761; 8 members each): 30 families (B4 18, B1 6, A3 4, B3 2), none outside.
- **Control, non-coprime classes.** On (0,2), (0,4), (2,4), (0,6), (0,14), (6,9), (10,15) the same detector finds 22 families outside the seven shapes. Examples: (e, f, w, t) = (n/2, 1, 1, 1) on even n, and (n/4, 5, 1, 1) on n ≡ 0 mod 4, both for (B). So the detector is not blind, and the hypothesis gcd(r, m) = 1 is needed; these are exactly the case the proof excludes with it.
- **Identities.** Checked at 2000 random integer points:
  - (5efw − X)(5ewt − X) = X² + 5e²w + 5ew·[5efwt − X(t+f) − e];
  - a·t − (e+f) equals the (A) expression, and a·t − (Xf+e) equals the (B) expression;
  - 5ft − 1 − t − f = (f−1)(t−1) + 4ft − 2, and the minimum of 5fwt − 1 − (t+f) over f, w, t ≤ 40 is 2.
- **Degree split.** Enumerating degree tuples 0..6 that satisfy the two degree equations gives exactly the branches the proof treats: (k,0,0,0) and (0,k,0,0), or d_e + d_f + d_w = 1 with any d_t, plus the f↔t mirror images for (B).
- **Limit of the experiment.** It only sees degree ≤ 2 and the classes listed; the general case rests on the proof below.

**The proof, step by step.**
1. C is infinite, so the equation is a polynomial identity. Each letter is positive at arbitrarily large n, hence nonzero with positive leading coefficient; a constant letter is a positive integer. Holds.
2. a := 5efw − X is an integer at the n in question, has degree ≤ 1 in the branches where it is used, and is nonzero because a·t equals a positive quantity. Holds.
3. (A), degrees: the right side has no cancellation, so d_e + d_f + d_w + d_t = max(1 + d_t, d_e, d_f).
   - Maximum d_e (ties included): f, w, t are constants and e = (Xt + f)/(5fwt − 1), which is A2 with e and f swapped. A tie d_e = d_f is impossible since the maximum is ≥ 1. Holds.
   - Otherwise d_e + d_f + d_w = 1 and a·t = e + f.
     - w linear: a·t is a nonzero constant, so a and t are constants, a = (e+f)/t is a positive integer, w = (X + a)/(5ef). This is A1. Holds.
     - e linear: deg(a·t) = 1. If t is constant this is the A2 case again (already covered by the tie). Otherwise a is a positive integer constant, e = (X + a)/(5fw), t = (e+f)/a. This is A3. Holds; f linear is the mirror image.
4. (B), with d_t ≥ d_f by symmetry: d_e + d_f + d_w + d_t = max(1 + d_t, d_e).
   - Maximum d_e: f, w, t are constants and e·c = X(t+f) with c = 5fwt − 1 > t + f. By the Chinese remainder theorem C contains arbitrarily large n prime to c: primes dividing c and m do not divide n because gcd(r, m) = 1, and for the others one imposes n ≡ 1. For such n, c divides t + f < c, a contradiction. Holds.
   - Otherwise d_e + d_f + d_w = 1 and a·t = Xf + e.
     - w linear: deg(a·t) = 1, so exactly one of a, t is constant. t constant gives B2, a constant gives B1. Holds.
     - e linear: t constant would be the excluded tie, so a is constant, giving B3. Holds.
     - f linear: d_t ≥ 1 and deg(a·t) = 2, so (deg a, d_t) is (0,2) or (1,1). The first is B4. In the second, a·(5ewt − X) = X² + 5e²w, which has no real root, so it cannot have the degree-1 factor a. Holds.
5. Whenever a is constant it is an integer (step 2) and positive (a·t(n) > 0). Holds.

In each terminal case the formulas match the corresponding row of the Statement 4 table (fixed letters and "other letters" columns); I compared all seven.

**Remarks, not gaps.**
- In (A), the sub-case "e linear, t constant" is already covered by the first bullet through the tie; the repetition is harmless.
- The heading "the only polynomial families" is broader than the theorem. The scope paragraph says so itself: it is the letters e, f, w, t that are assumed polynomial on a whole class, not x, y, z. The statement as written is what is proved.

REASON: Every step of the degree argument checks by hand, the two exclusions (c > t+f with gcd(r,m)=1, and X² + 5e²w having no linear factor) are correct, and an exhaustive hunt over 1506 coprime classes found only the seven shapes.
VERDICT: pass
