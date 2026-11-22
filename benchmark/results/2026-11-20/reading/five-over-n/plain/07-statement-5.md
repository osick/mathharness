{"id": "Statement 5", "title": "83 covered residue classes; ten residues mod L remain", "rests_on_open": null, "verdict": "pass", "reason": "All 83 classes verify exhaustively over full periods, the Lean theorems state exactly these 83 pairs, and an independent full sieve mod L leaves exactly the ten listed residues with the claimed (mod 19, mod 23) pairs.", "usd": 2.1929, "seconds": 198, "error": ""}
---
# Referee report: Statement 5 (`result.md`, lines 234–343)

## The statement in my words

1. For each of 83 pairs (M, r), every n ≥ 2 with n ≡ r (mod M) satisfies 5/n = 1/x + 1/y + 1/z in positive integers. Eight pairs are multiples (r = 0 for M = 2, 3, 5, 7, 13, 17, 19, 23); 75 come from the families A1–B4 of Statement 4 with the listed fixed letters.
2. Corollary: with L = 121 687 020 = 278460·19·23, the union of these classes misses exactly ten residues mod L. All ten are ≡ 1 (mod 278460), with (n mod 19, n mod 23) in the listed ten pairs.
3. Side remarks: the 44 classes with M | 278460 leave only 1 mod 278460; the 64 classes with M | 6 404 580 leave n ≡ 1 (mod 278460) with n ≡ 1, 4, 6 (mod 23).

## Attempts to break it

- **Counts.** The table has 75 rows, all distinct; with the 8 multiples that is 83 distinct pairs. Their lcm is exactly 121 687 020 = 4·9·5·7·13·17·19·23.
- **Multiples.** All eight identities check exactly in the form 5xyz = d(yz + xz + xy), e.g. 5/19 = 1/4 + 1/77 + 1/5852.
- **Each of the 75 rows, exhaustively.** For every row I computed the letters e, f, w, t from the family formulas of Statement 4 in exact rational arithmetic, for n = r + Mk over more than one full period of the family's integrality condition (period 5·(product of the three fixed letters), or m for A2). That is 8488 values of n in total. In every case the letters are positive integers, the hypothesis of (A) or (B) holds, and 5xyz = n(yz + xz + xy). Zero failures. Since integrality is periodic, this covers all n in each class, not a sample.
- **Boundary.** Every family row has 2 ≤ r < M, so no class contains n = 1 and the smallest member is n = r itself (the k = 0 case, checked). Brute force over 1 ≤ n < 700 finds n = 1 as the only unsolvable value.
- **Corollary.** My own sieve over all 121 687 020 residues (not only the coprime ones) leaves exactly 1, 12809161, 17821441, 19213741, 37035181, 56248921, 56805841, 83259541, 95233321, 102473281, identical to the list. All are ≡ 1 (mod 278460), and their (mod 19, mod 23) pairs are exactly the ten claimed. A second route (testing only n = 1 + 278460j, j < 437) gives the same ten. Since 278460, 19 and 23 are pairwise coprime, the "hence" sentence is equivalent to the residue list.
- **Side remarks.** 44 classes have M | 278460 and leave only {1}. 64 classes have M | 6 404 580 and leave {1, 5012281, 5569201}, i.e. (1 mod 278460; 1, 6, 4 mod 23). The cited files `cover_278460.json`, `cover_6404580.json` and `cover_121687020.json` contain exactly the corresponding table rows (38, 57, 75 family classes).
- **Forward reference.** 17821441 and 56248921 do have pairs (11,6) and (10,6), as the sentence about Statement 10 says.

## Lean read-back

- `Results.lean` contains exactly 83 theorems and nothing else besides the import, namespace and doc comments: no `def`, `notation`, `macro`, `axiom`, `sorry` or `native_decide`.
- Each has literally the form `theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n`, with `Solvable` the given definition. The set of (M, r) equals the 83 pairs of the statement.
- The theorems are not vacuous: each hypothesis is satisfiable, and the conclusion is the cleared-denominator form of the equation.
- The family and letters named in the 75 doc comments agree with the table (0 mismatches).
- I hand-checked one quadratic B4 term (`mod_1190_421`): 5·(34k+13)·7 = n + 34 and 1 + n(34k+13) = 34(1190k² + 876k + 161) both hold.
- I did not rebuild the project; the build and axiom report are taken as given, as permitted.

## The proof, step by step

- "Multiples of a solvable d are solvable": multiply x, y, z by k. Holds.
- "Every n in the class satisfies the condition of the named family": the write-up calls this a finite congruence check without displaying it. I redid it in full (above) and it holds for all 75 rows. Statement 4, taken as given, then yields solvability; my check also verified the final identity directly.
- The corollary is a computation over a finite, fully enumerated set (all residues mod L), and I reproduced it by two routes. It proves exactly what it says.

Every step holds. I found no gap.

## Minor remarks (not gaps)

- The clause "this reproduces a result attributed in the literature to B. M. Stewart, 1964" cannot be checked: no source is in the folder. It is an attribution, not used in the proof; the computed fact beside it is verified.
- The shares quoted in the headline belong to Statements 5 and 10 together (85 theorems), not to Statement 5 alone; Statement 5 itself leaves 10 residues, as it says.

REASON: All 83 classes verify exhaustively over full periods, the Lean theorems state exactly these 83 pairs, and an independent full sieve mod L leaves exactly the ten listed residues with the claimed (mod 19, mod 23) pairs.
VERDICT: pass
