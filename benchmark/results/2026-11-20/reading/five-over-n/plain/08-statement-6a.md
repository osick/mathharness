{"id": "Statement 6a", "title": "No single family contains one of the remaining classes", "rests_on_open": null, "verdict": "pass", "reason": "Every divisibility step for the seven families holds, the finite candidate list is enumerated completely by `exhaust.py`, and my rerun plus two independent brute-force checks found no family for any of the nine classes (n₀ = 1 is Statement 7).", "usd": 2.0907, "seconds": 385, "error": ""}
---
# Referee report: Statement 6a (`result.md`, line 355)

## The statement in my words

Let L = 121 687 020 = 4·9·5·7·13·17·19·23, and let n₀ be one of the ten residues mod L that Statement 5 leaves uncovered. No family A1–A3, B1–B4 of Statement 4, with any positive integers as fixed letters, has all of {n ≥ 1 : n ≡ n₀ mod L} in its set of n. Consequently no class r mod M with M ∣ L that lies in one family's set meets the ten classes.

## What I tried in order to break it

1. **Residues.** All ten are ≡ 1 (mod 278460), coprime to L, with the (mod 19, mod 23) pairs listed in Statement 5. So gcd(n₀, L) = 1 holds, as the proof assumes.
2. **Rerun of `search/exhaust.py`** on the nine n₀ ≠ 1 plus the two controls: 8748 ordered pairs (u, v), 1 161 978 candidates, 0 families for each of the nine. The controls 114447061 and 120294721 return exactly B3 (5424,161,19) and B3 (454,161,19), the rows of the table. Runtime was 7 s, and the numbers match the write-up.
3. **Independent brute force on small moduli.** I wrote my own integrality test for the seven families, without using `search.solution`. For M ∈ {10, 20, 30, 40, 60, 70, 90, 130, 140, 180, 210, 420, 630, 1260} and every n₀ coprime to M, I enumerated all families with two letters ≤ 30 and the third ≤ 30 (A1: all t ∣ e+f; A2, B2) or a ≤ 4000 (A3, B1, B3, B4) that are valid at k = 0, 1, 2. This used none of the proof's divisibility restrictions. It found 29 346 families; every one is in the output of `exhaust.search`, and nothing `exhaust` found within those bounds was missed by the brute force. So neither the proof's necessary conditions nor their coding loses a family.
4. **Direct brute force on L.** For all 8748 pairs and every a ≡ −n₀ (mod 5uv) with a ≤ 200 000, I tested A3, B1, B3, B4 at k = 0, 1, 2 with no divisor restriction on a (4 810 597 values of a). The nine classes gave 0 hits; the two controls gave their table families again.
5. **`search/exhaust_test.py`** on `cover_121687020.json`: 75 targets, 0 missing cover families, as claimed.

I found no counterexample.

## The proof, step by step

The proof only uses n₀, n₀+M and, for B4, n₀+2M, all of which are in the class. The search tests k = 0..3, so a rejected candidate really fails on the class.

- **n₀ = 1:** cited from Statement 7, taken as given. The class contains n = 1, which is in the scope of Statement 4's "n ≥ 1".
- **A1:** 5ef ∣ M and a ≡ −n₀ (mod 5ef) follow from two consecutive members. 1 ≤ a ≤ e+f < 5ef holds because 5ef − e − f ≥ 3, so a and t are determined. Holds.
- **A2:** m ∣ Mt, and m ≡ −1 (mod t) gives gcd(m, t) = 1, so m ∣ M. Holds.
- **A3:** 5fw ∣ M; e moves by M/(5fw) and a ∣ e+f at both points, so a ∣ M/(5fw). Holds.
- **B1:** a ∣ Mf. A prime p ∣ gcd(a, f) divides 5ef ∣ M and divides n₀ ≡ −a, contradicting gcd(n₀, M) = 1. So a ∣ M. Holds.
- **B2:** for pʲ ∥ e, pʲ divides n₀(t+f) and M(t+f), and p cannot divide both n₀ and M, so e ∣ t+f. Then 5ft ∣ n₀s+1 gives gcd(s, 5ft) = 1 and 5ft ∣ M, and s < 5ft is determined. Holds.
- **B3:** at = eS − af with S = 1+5f²w is correct algebra, and a ∣ e₀S, a ∣ (e₀+c)S give a ∣ cS. Holds.
- **B4:** gcd(a, 5ew) = 1 is shown before it is used to cancel 5ew from the differences 5ew·c(2f₀+c) and 5ew·c(2f₀+3c). gcd(a, f₀) = 1 holds. For odd p the argument gives pʲ ∣ c. For p = 2: n+a is odd, so f₀ and f₀+c are odd and c = 2c₁; both sub-cases give 2ʲ ∣ 4c. So a ∣ 4c. Holds.

**Code against proof.** The pairs are all ordered (u, v) with uv ∣ M/5; the count 8748 = 6·6·3⁵ is right. The candidate lists per family are exactly the sets derived above, and A2 runs over all ordered factorisations of (m+1)/5 for m ∣ M with m ≡ 4 (mod 5). `search.solution` returns None only when a letter is non-integral, so a valid family is never rejected. Factoring uses trial division, Miller–Rabin with 12 bases (deterministic far beyond the ≤ 3·10¹⁵ needed for c·S) and rho.

**"Consequently".** If r mod M with M ∣ L meets the class n₀ mod L, it contains it, so the main claim applies. The "by 4a" parenthesis follows from Statement 4a, taken as given, because a polynomial that is integer-valued at all large k is integer-valued at all k. "The most that can be proved" is meant as coverage for this L with one family per theorem, and in that sense it follows.

**Remarks, not gaps.** The docstring of `exhaust.py` points to "Statement 9a", a stale reference. The statement is computer-assisted in Python, not Lean, as its header says; the computation enumerates exactly the finite candidate set the proof derives, and I reproduced it.

REASON: Every divisibility step for the seven families holds, the finite candidate list is enumerated completely by `exhaust.py`, and my rerun plus two independent brute-force checks found no family for any of the nine classes (n₀ = 1 is Statement 7).
VERDICT: pass
