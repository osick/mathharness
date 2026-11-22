{"id": "Corollary 4", "title": "Exact recurrence for t_{m+1} from t_m", "rests_on_open": null, "verdict": "pass", "reason": "Given Lemma 2 (both t_m and t_{m+1} lie in {0,…,m−1}) and Lemma 3 (t_{m+1} ≡ t_m − 1 mod m), uniqueness of the residue representative in {0,…,m−1} forces the stated value in both cases for every m ≥ 1, including m = 1, and a computation for m < 3000 found no counterexample.", "usd": 0.446, "seconds": 25, "error": ""}
---
**Referee report: Corollary 4 (exact recurrence), `result.md` line 33**

**The statement in my words.** With x_m the first term of the sequence that is ≥ m², and t_m = x_m − m², the claim is that for every m ≥ 1: t_{m+1} = t_m − 1 if t_m ≥ 1, and t_{m+1} = m − 1 if t_m = 0.

**What it rests on.** There is no `lean/` folder in the working directory, so nothing here rests on Lean; the proof is purely the written one. It cites two other statements of the write-up, which I take as given within their hypotheses:
- Lemma 2: 0 ≤ t_m ≤ m − 1 for m ≥ 1, and 0 ≤ t_m ≤ m − 2 for m ≥ 2.
- Lemma 3: t_{m+1} ≡ t_m − 1 (mod m) for every m ≥ 1.

**Attempts to break it.**
- Direct computation of the sequence for all m from 1 to 2999: the recurrence held at every m (zero failures).
- In the same run, the two range hypotheses (0 ≤ t_m ≤ m − 1 and 0 ≤ t_{m+1} ≤ m − 1) and the congruence of Lemma 3 also held at every m.
- First values t_1..t_17 = 0, 0, 1, 0, 3, 2, 1, 0, 7, 6, 5, 4, 3, 2, 1, 0, 15, which match the recurrence by hand.
- Boundary m = 1: t_1 = 0, so the second case applies and predicts t_2 = m − 1 = 0. Indeed x_2 = 4 and t_2 = 0. The first case is vacuous at m = 1, since t_1 ≥ 1 is impossible; the modulus 1 causes no trouble because {0,…,m−1} = {0}.
- Boundary m = 2: t_2 = 0 predicts t_3 = 1; indeed x_3 = 10 and t_3 = 1.
- Exhaustiveness of the cases: t_m ≥ 0 by definition (x_m ≥ m²), so "t_m ≥ 1" and "t_m = 0" cover everything.

**The proof, step by step.**
1. *t_{m+1} lies in {0,…,m−1}.* This is Lemma 2's sharper bound applied at index m+1 ≥ 2: t_{m+1} ≤ (m+1) − 2 = m − 1. That is within Lemma 2's hypotheses for every m ≥ 1. Lemma 2's proof also derives this bound separately, but the stated lemma already covers it. Holds.
2. *An integer in {0,…,m−1} is determined by its residue mod m.* Two such integers differ by less than m in absolute value, so if congruent they are equal. Holds, including for m = 1.
3. *Case t_m ≥ 1.* By Lemma 2, t_m ≤ m − 1, so t_m − 1 lies in {0,…,m−2}, a subset of {0,…,m−1}. By Lemma 3, t_{m+1} ≡ t_m − 1 (mod m). Both sides lie in {0,…,m−1}, so by step 2 they are equal. Holds. This is the only place the upper bound t_m ≤ m − 1 is needed, and it is supplied.
4. *Case t_m = 0.* Lemma 3 gives t_{m+1} ≡ −1 ≡ m − 1 (mod m). Both t_{m+1} and m − 1 lie in {0,…,m−1}, so they are equal. Holds.

**Scope.** The statement quantifies over all m ≥ 1 and the proof covers all m ≥ 1 with no computation in the argument; the numerical run is only my refutation attempt. Every hypothesis used (the two ranges and the congruence) is exactly what the cited Lemmas 2 and 3 state, for the indices at which they are applied.

**Minor remarks (not gaps).**
- The phrase "using Lemma 2 (so … 0 ≤ t_{m+1} ≤ m−1)" in the statement is really a proof remark placed inside the statement; it is harmless.
- The proof does not say explicitly that the bound on t_{m+1} is Lemma 2 at index m+1; it is a one-line reading, given above in step 1.

REASON: Given Lemma 2 (both t_m and t_{m+1} lie in {0,…,m−1}) and Lemma 3 (t_{m+1} ≡ t_m − 1 mod m), uniqueness of the residue representative in {0,…,m−1} forces the stated value in both cases for every m ≥ 1, including m = 1, and a computation for m < 3000 found no counterexample.
VERDICT: pass
