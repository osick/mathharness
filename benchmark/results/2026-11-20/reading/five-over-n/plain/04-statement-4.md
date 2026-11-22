{"id": "Statement 4", "title": "Seven families of solvable residue classes", "rests_on_open": null, "verdict": "pass", "reason": "Each family's integrality condition, positivity and the hypothesis of (A)/(B) follow by the one-line algebra given, I re-derived each and found no failure in about 14,000 exact small-case checks, and the only unstated step (B4 periodicity) is a two-line verification.", "usd": 1.7525, "seconds": 156, "error": ""}
---
# Referee report: Statement 4 (seven families of solvable residue classes), `result.md` line 126

## The statement in my words

Fix positive integers for the "fixed" letters of one of seven families (A1, A2, A3 for identity (A); B1, B2, B3, B4 for identity (B)). Define the remaining letters among e, f, w, t by the table's formulas. Then, for every n ≥ 1 at which those formulas give integers:

- all of e, f, w, t are positive integers;
- 5efwt = nt + e + f (A-families) or 5efwt = n(t+f) + e (B-families);
- hence n is solvable, by Statements 1 and 2.

The set of such n is claimed to be a union of residue classes, described by the "condition on n" column. A rider on B3 says the condition is the single class n ≡ −a mod 5fw·a/gcd(a, 1+5f²w), with no second condition when a ∣ 1+5f²w.

## Attempts to break it

- **Exhaustive small cases, exact rational arithmetic.** Fixed letters e, f, w, t ≤ 8; a ≤ 12 for A3 and B1, a ≤ 24 for B3 and B4; n = 1..399. For every tuple I tested that "formulas give integers" is equivalent to the table's condition on n. On every hit I tested positivity, the hypothesis of (A) or (B), and 5xyz = n(yz+xz+xy) for the x, y, z of Statements 1 and 2.
  - Hits: A1 1469, A2 1604, A3 1752, B1 1911, B2 1808, B3 3185, B4 2373. No assertion failed.
- **Boundary n = 1.** The statement quantifies over n ≥ 1, and 5/1 is not solvable, so a hit at n = 1 would refute it. The least n hit was 3 (A1, A2, A3) and 2 (B1 to B4), so n = 1 never occurs in this range. For A1 by hand: 5ef − (1+e+f) = (e−1)(f−1) + 4ef − 2 ≥ 2, so w < 1 at n = 1.
- **B3 modulus rider.** Membership equals n ≡ −a mod 5fw·a/gcd(a, 1+5f²w) for all a ≤ 24, f, w ≤ 8, n < 400.
- **B3 example.** 1 + 5·169 = 846 = 9·94, −94 ≡ 36 and −9 ≡ 56 mod 65.
  - n = 36: e = 2, t = 5, and 5·2·13·5 = 650 = 36·18 + 2.
  - n = 56: e = 1, t = 81, and 5·13·81 = 5265 = 56·94 + 1.
- **B4 "union of residue classes" (quadratic in n).** Membership is invariant under n ↦ n + 5aew for all tested letters. For (a,e,w) = (34,1,7) the set is exactly {421, 701} mod 1190.
- **Rows of later tables that use the less obvious families.** Nine B4 rows, two B1 rows and the A3/B4 leaves of Statement 10 each satisfy the family condition for 300 consecutive members of the class.
- **Closing remark on B3.** A sieve mod 278460 with the 38 family classes of `search/cover_278460.json` plus multiples of 2, 3, 5, 7, 13, 17 leaves only {1}. Dropping the B3 classes leaves 49 residues, so the remark is accurate.

## Reading the Lean lemmas cited

`solvable_A`, `solvable_B`, `solvable_A3`, `solvable_B1` in `lean/FiveOverN/Basic.lean` take naturals n, e, f, w, t > 0 (and a in the last two) with the hypothesis and conclude `Solvable n`.

- `solvable_A`: 5efwt = nt+e+f.
- `solvable_B`: 5efwt = n(t+f)+e.
- `solvable_A3`: 5efw = n+a and e+f = at.
- `solvable_B1`: 5efw = n+a and e+nf = at.

They are not vacuous: n = 3, e = f = w = t = 1 satisfies (A). They formalise the identities only, not the table of families. The write-up does not claim otherwise ("proved", with Lean named only for these lemmas), so Statement 4 rests on the paper proof.

## The proof, step by step

1. **Condition column equals integrality.**
   - A1, A2, B1, B2, B4: immediate from the formulas. For A2, m = 5ewt − 1 ≥ 4.
   - A3: e ∈ ℤ and a ∣ e+f ⇔ n + a = 5fw(−f + ak) ⇔ n ≡ −a − 5f²w (mod 5afw). Holds in both directions.
   - B3: n = 5fwe − a gives e + nf = e(1+5f²w) − af, so t ∈ ℤ ⇔ a ∣ e(1+5f²w). Holds.
2. **Positivity.** Each formula is a quotient of sums of positive terms by a positive number (n ≥ 1, fixed letters ≥ 1, a = (e+f)/t ≥ 1 in A1, m ≥ 4 in A2). Holds.
3. **Hypotheses.**
   - A1 and A3: 5efw = n + a and at = e + f, so 5efwt = nt + e + f.
   - A2: f(5ewt − 1) = nt + e.
   - B1, B3, B4: 5efw = n + a and at = e + nf, so 5efwt = n(t+f) + e.
   - B2: the definition of w. All hold.
4. **Solvability.** Statements 1 and 2 apply, since n, e, f, w, t are positive integers. Holds.
5. **"Union of residue classes".** Evident from the condition column for A1, A2 (one class, gcd(t, m) = 1), A3, B1, B2. For B3 it follows from the rider: a ∣ eS ⇔ a/gcd(a,S) ∣ e. For B4 the proof paragraph does not spell it out. It takes two lines: n ↦ n + 5aew changes f by a and e + nf by na + 5aewf + 5a²ew ≡ 0 (mod a). The write-up gives this line later, in the proof of Statement 15. The union may be empty and is intersected with n ≥ 1; both are harmless.

Every step holds.

## Minor remarks (not gaps)

- The B4 periodicity above is asserted in the statement's parenthesis but only justified later in the write-up.
- "Positivity is clear" is terse but correct.

REASON: Each family's integrality condition, positivity and the hypothesis of (A)/(B) follow by the one-line algebra given, I re-derived each and found no failure in about 14,000 exact small-case checks, and the only unstated step (B4 periodicity) is a two-line verification.
VERDICT: pass
