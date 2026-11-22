{"id": "Lemma 5", "title": "5 | n + w on class forces 5 | M, 5 ∤ w", "rests_on_open": null, "verdict": "pass", "reason": "With gcd(r, M) = 1 in force from the enclosing statement, the CRT step gives 5 | M, coprimality gives 5 ∤ n and hence 5 ∤ w, and an exhaustive check over M ≤ 60 found no counterexample.", "usd": 0.5243, "seconds": 26, "error": ""}
---
**Referee report: Lemma 5 (`result.md`, line 754)**

**The statement, in my words.** The lemma sits inside the proof of part (a) of the surrounding statement, whose standing hypotheses are `M ≥ 1` and `gcd(r, M) = 1`. `P` is the set of all `n ≥ 1` with `n ≡ r (mod M)`, and (F3) records that every `n ∈ P` is prime to `M`. The claim: if `w` is an integer with `5 | n + w` for every `n ∈ P`, then `5 | M` and `5 ∤ w`.

**Attempts to refute.**
- Exhaustive check: all `M ≤ 60`, all `r` in `1..M` with `gcd(r, M) = 1`, all `w` in `[−12, 12]`, with `P` truncated to `n ≤ 40M`. The hypothesis held for 960 triples `(M, r, w)`; all 960 had `5 | M` and `5 ∤ w`. No counterexample.
- Truncating `P` loses nothing: `n + w mod 5` has period dividing 5 along the class, and 40 terms were tested.
- Boundary `M = 1`: `P` is all `n ≥ 1`, and `n = 1, 2` give `5 | 1`, so the hypothesis never holds and the lemma is vacuously true.
- Boundary `w = 0`: the hypothesis says `5 | n` on `P`; with `5 ∤ M` it fails, and with `5 | M` it contradicts (F3). Consistent.
- Dropping coprimality: the lemma becomes false, e.g. `M = 5, r = 5, w = 0` (the run also found `w = ±5, ±10`). So `gcd(r, M) = 1` is essential; it is a stated hypothesis of (a) and is cited as (F3) just above the lemma, so the lemma is correctly scoped.

**The proof, step by step.**
1. *"If `5 ∤ M`, `P` contains `n ≡ 0` and `n ≡ 1 (mod 5)`."* Holds: `gcd(5, M) = 1`, so by the Chinese remainder theorem the systems `n ≡ r (mod M)`, `n ≡ c (mod 5)` have positive solutions for `c = 0, 1`. This is the remark made immediately before the lemma.
2. *"So `5 | w` and `5 | 1 + w`."* Holds: apply the hypothesis to those two `n`. Subtracting gives `5 | 1`, a contradiction, hence `5 | M`.
3. *"Hence `5 ∤ n`."* Holds: by (F3), `gcd(n, M) = 1` for `n ∈ P`, and `5 | M`. (F3) itself is immediate, since `gcd(n, M) = gcd(r, M) = 1`.
4. *"Hence `5 ∤ w`."* Holds: `P` is non-empty; take any `n ∈ P`. Then `5 | n + w` and `5 ∤ n` force `5 ∤ w`.

Every step is justified in a line or two. The lemma uses nothing from Statement 14 beyond the standing hypothesis `gcd(r, M) = 1`, and no Lean theorem is involved.

**Scope.** The lemma quantifies over `P`, the whole class. The later applications I read (Families 1, 3 and 5) apply it to conditions of the form `x = (n + e)/5` or `z = (n + k)/5` being an integer on all of `P`, which is what (F1) supplies. Whether (F1) holds is Statement 14's business, not this lemma's.

**Remark (not a gap).** The lemma's wording does not repeat `gcd(r, M) = 1`; it relies on the "Notation" paragraph and (F3) of the enclosing proof. Read in place, this is unambiguous.

REASON: With gcd(r, M) = 1 in force from the enclosing statement, the CRT step gives 5 | M, coprimality gives 5 ∤ n and hence 5 ∤ w, and an exhaustive check over M ≤ 60 found no counterexample.
VERDICT: pass
