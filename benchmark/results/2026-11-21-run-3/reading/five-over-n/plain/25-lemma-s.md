{"id": "Lemma S", "title": "p-adic valuation bound v_p(V) ≥ ⌈s/2⌉", "rests_on_open": null, "verdict": "pass", "reason": "The two-case valuation argument (`v ≥ s` trivial; `v < s` forces `v_p(U) = v`, so `2v ≥ s`) is complete and correct for all primes, all `s ≥ 1` and all integers, and an exhaustive search of 7161 hypothesis-satisfying triples found no counterexample.", "usd": 0.5016, "seconds": 23, "error": ""}
---
**Referee report: Lemma S (`result.md`, line 758)**

**Statement, in my words.** Let `p` be prime, `s ≥ 1`, and `U, V, E` integers with `p ∤ E`, `U ≡ EV (mod pˢ)` and `pˢ | UV`. Then `v_p(V) ≥ ⌈s/2⌉`. Here `v_p(0) = +∞`.

**Attempts to refute.**
- Exhaustive search over `p ∈ {2,3,5,7}`, all `s ≥ 1` with `pˢ ≤ 800`, `E` from `−p−1` to `2p+1` with `p ∤ E`, and `U, V` over a window including negatives and zero for `pˢ ≤ 130` (one full residue system otherwise). 7161 triples satisfy the hypotheses and none violates the conclusion.
- The bound is sharp: 4732 of those triples have `v_p(V) = ⌈s/2⌉` exactly, so the lemma does not claim too much (e.g. `p=2, s=3, E=1, U=V=4`: `8 | 16`, `v_2(V) = 2 = ⌈3/2⌉`).
- Boundary cases checked by hand:
  - `V = 0`: `v_p(V) = ∞`, so the conclusion holds.
  - `U = 0`: then `pˢ | EV` and `p ∤ E` give `v_p(V) ≥ s ≥ ⌈s/2⌉`.
  - `s = 1`: the claim is `p | V`. From `p | UV`, either `p | V`, or `p | U`, in which case `p | EV` and so `p | V`.
  - `p = 2` and negative `E`, `U`, `V`: no special behaviour; only `p ∤ E` is used.
- Each hypothesis is needed:
  - Without `p ∤ E`: `p=2, s=2, E=2, V=1, U=2` gives `U ≡ EV (mod 4)`, but `4 ∤ UV` — take instead `U=4, V=1, E=4`: `4 | UV`, `U ≡ EV`, yet `v_2(V) = 0 < 1`.
  - Without the congruence: `U = pˢ, V = 1`.
  - The lemma states both, so nothing is missing.

**The proof, step by step.** The write-up's proof is the single parenthesis "If `v = v_p(V) < s`, then `v_p(U) = v`, so `2v ≥ s`."

1. Case `v ≥ s` (including `V = 0`): then `v ≥ s ≥ ⌈s/2⌉`. The proof leaves this case implicit; it is immediate.
2. Case `v < s`: write `U = EV + pˢm`. Since `p ∤ E`, `v_p(EV) = v < s ≤ v_p(pˢm)`. The ultrametric property with distinct valuations gives `v_p(U) = v` exactly. In particular `U ≠ 0`. This step holds.
3. Then `v_p(UV) = 2v`, and `pˢ | UV` gives `2v ≥ s`. This step holds.
4. `v` is an integer with `v ≥ s/2`, hence `v ≥ ⌈s/2⌉`. The proof leaves this implicit; it is immediate.

Every step holds, for all objects the statement quantifies over: any prime including 2, any `s ≥ 1`, any integers including zero and negatives. The lemma cites no other statement and does not rest on Lean or on a computation.

**Scope.** I checked only Lemma S itself. Whether its hypotheses are met where it is used (Families 3, 6 and 7, lines 788, 817, 829) is a matter for the referees of those steps.

REASON: The two-case valuation argument (`v ≥ s` trivial; `v < s` forces `v_p(U) = v`, so `2v ≥ s`) is complete and correct for all primes, all `s ≥ 1` and all integers, and an exhaustive search of 7161 hypothesis-satisfying triples found no counterexample.
VERDICT: pass
