{"id": "Statement 2", "title": "Type I identity for 5/n", "rests_on_open": null, "verdict": "pass", "reason": "The four-line rational computation is correct at every step for all positive integers satisfying the two hypotheses, the cleared form factors as n·w²·h·XY·[h(5wXY−nk−1)+n(hk−X−Y)], and exhaustive small-case checks found no failure.", "usd": 0.9212, "seconds": 70, "error": ""}
---
**Referee report: Statement 2 (Type I identity), `result.md` lines 112–119**

**The statement in my words.** For positive integers n, w, X, Y, h, k with X + Y = hk and nk + 1 = 5wXY, the rational identity 5/n = 1/(whX) + 1/(whY) + 1/(nwXY) holds. The three denominators are positive integers, so n is solvable with the explicit triple (whX, whY, nwXY).

**Attempts to refute.**
- **Parameter enumeration.** I took all w, X, Y in 1..13, every divisor h of X+Y, k = (X+Y)/h, and kept the cases where k divides 5wXY − 1, with n the quotient. That gave 3014 tuples and 461 distinct n. Using exact `Fraction` arithmetic, I checked both the identity and the cleared form 5xyz = n(yz+xz+xy): 0 failures.
- **Full box.** All (n, w, X, Y, h, k) in 1..7 to the sixth power: 11 tuples satisfy both hypotheses, 0 failures.
- **Boundary n = 1.** 5/1 is not a sum of three unit fractions, so the hypotheses must be unsatisfiable there. They are: k = 5wXY − 1 and hk = X + Y would force X + Y ≥ 5XY − 1, which is false for X, Y ≥ 1 (at X = Y = 1 it reads 2 ≥ 4). The enumeration agrees: the smallest n hit is 2.
- **Smallest instance.** n = 2, w = X = Y = h = 1, k = 2 gives 5/2 = 1 + 1 + 1/2, which is correct. So the statement is not vacuous.
- **Role of each hypothesis.** With x = whX, y = whY, z = nwXY and no hypotheses, 5xyz − n(yz+xz+xy) = n·w²·h·XY·[ h(5wXY − nk − 1) + n(hk − X − Y) ]. I checked this by hand: both sides equal n·w²·h·XY·(5whXY − h − n(X+Y)). It also held on 200000 random integer 6-tuples up to 10⁶ with 0 mismatches. The bracket vanishes exactly under the two stated equations, so no hypothesis is missing and none is superfluous.

**The Lean theorem read back** (`lean/FiveOverN/Families.lean:64`).
`theorem typeI (n w X Y h k : Nat) (hn : 0 < n) (h1 : X + Y = h * k) (h2 : n * k + 1 = 5 * w * X * Y) : Solvable n`
- **Hypotheses.** They are weaker than the paper's: only n > 0 is assumed. This is sound, because h2 forces 5wXY ≥ 1, hence w, X, Y > 0, and then h1 forces h, k > 0. The proof derives exactly these facts.
- **Arithmetic.** There is no Nat subtraction or division anywhere, so no truncation artefact. `5 * w * X * Y` is plain left-associated multiplication.
- **Conclusion.** It is only `Solvable n`, i.e. existence of some x, y, z > 0 with 5xyz = n(yz+xz+xy). The explicit triple of Statement 2 appears as the witness inside the proof (`⟨w*h*X, w*h*Y, n*w*X*Y, …⟩`) but not in the theorem's statement.
- **Consequence.** Lean certifies the corollary "n is solvable", which is what every later use needs. It does not literally certify the displayed formula, so "machine-checked" in the status paragraph is accurate for the consequence, not for the formula. This is a labelling imprecision, not a gap, because the paper proof carries the formula on its own.
- **Not vacuous.** The instance n = 2 above satisfies the hypotheses.
- I did not rerun `lake build`; I took the build as given, as permitted.

**The paper proof, step by step.**
1. 1/(whX) + 1/(whY) = (Y + X)/(whXY). This is a common denominator and needs w, h, X, Y ≠ 0, which is given. Holds.
2. (X+Y)/(whXY) = hk/(whXY) = k/(wXY). This uses the hypothesis X + Y = hk and cancels h ≠ 0. Holds.
3. k/(wXY) + 1/(nwXY) = (nk + 1)/(nwXY). Common denominator, n ≠ 0. Holds.
4. (nk+1)/(nwXY) = 5wXY/(nwXY) = 5/n. This uses the hypothesis nk + 1 = 5wXY and cancels wXY ≠ 0. Holds.

Every step is a one-line rational-arithmetic identity, and I could justify each one myself. There is no "clearly" or "similarly", and no step uses anything beyond the two stated equations and positivity.

**Scope.** The statement quantifies over all positive integers n, w, X, Y, h, k satisfying the two equations, and the proof is a general algebraic identity covering all of them; it is not a computation over enumerated cases. The statement does not claim that x, y, z are distinct, that every n admits such parameters, or any converse; that converse is Statement 3 and outside this report. The statement cites no other statement of the write-up.

**Remarks (not gaps).** The header "Lean: `FiveOverN.typeI`" would be more precise as "Lean: `typeI` proves the consequence `Solvable n`, with this triple as witness".

REASON: The four-line rational computation is correct at every step for all positive integers satisfying the two hypotheses, the cleared form factors as n·w²·h·XY·[h(5wXY−nk−1)+n(hk−X−Y)], and exhaustive small-case checks found no failure.
VERDICT: pass
