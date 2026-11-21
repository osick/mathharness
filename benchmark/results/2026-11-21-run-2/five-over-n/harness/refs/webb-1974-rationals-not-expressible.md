# Webb 1974: Stewart's result on 5/p as quoted in a refereed paper; a bound on the least denominator

**Citation.** William A. Webb, *Rationals Not Expressible as a Sum of Three Unit Fractions*,
Elemente der Mathematik **29** (1974), no. 1, 1-6. Zbl 0272.10012. EuDML: https://eudml.org/doc/141131.

**Read:** in full (6 pages), 2026-11-21.

**Files.**
- The paper (scan): `refs/src/webb-1974/webb-1974-rationals-not-expressible.pdf`
  (Göttinger Digitalisierungszentrum, https://gdz.sub.uni-goettingen.de/download/pdf/PPN378850199_0029/LOG_0004.pdf;
  page 1 of the file is the library's cover sheet, the article is on file pages 2-7).
- This file is the text copy; the passages are typed from the page images.

## Passages (verbatim)

Notation of the paper (p. 1): k a positive integer, δ_k = { n : k/n = 1/x + 1/y + 1/z; x, y, z positive
integers }, λ_k = sup of the n not in δ_k.

Page 1:

> It has been conjectured by Schinzel [5] that λ_k < ∞ for all k; some specific cases of this conjecture are
> due to Erdös [3] - k = 4; Sierpiński [5] - k = 5; and Aigner [1] - k = 6, 7.

> For example if the conjectures are correct λ_4 = 1, λ_5 = 1, λ_6 = 1 and λ_7 = 2, where the magnitude of 7/2
> alone implies that 2 ∉ δ_7.

Page 1, Lemma 2.1:

> Lemma 2.1 a/b = 1/x + 1/y if and only if there exist positive divisors d_1 and d_2 of b such that
> a | d_1 + d_2.

Page 2, Theorem 2.2:

> Theorem 2.2 Let k ≥ 4, p a prime such that (k, p) = 1, and let x ≤ y ≤ z be positive integers such that
> k/p = 1/x + 1/y + 1/z;    (2.1)
> then x ≤ (2p + 2)/k. Moreover, if x > 2p/k then either k | 2p + 1 and x = (2p + 1)/k or k | p + 1 and
> x = (2p + 2)/k.

Page 3, section III "Numerical Results":

> In this section we will give some examples of primes p for which (2.1) has no solution. Using Lemma 2.1 it
> can be shown that for a fixed k, (2.1) is solvable if p is an element of certain residue classes. For small
> values of k we can restrict our search for counterexamples to a very few residue classes. For example, for
> k = 5 Stewart [6] has shown that if (2.1) is unsolvable then p ≡ 1 (mod 278460). Using this he has shown
> that (2.1) is solvable for all p < 1,057,438,801. Yamamoto [8] has shown that for k = 4, (2.1) is solvable
> for all p < 10^7. This extends work done by Aigner [1], Bernstein [2], Palamà [4].

Page 4:

> For example consider the cases k = 5 and k = 10. If k = 5 we need consider only one residue class modulo
> 278460.

Page 5: for k = 6, "p ≡ 1, 61 or 541 (mod 660)" are the classes left; Theorem 3.1: the equations 6/p and 7/p
are solvable for all 3 ≤ p ≤ 100,000; Theorem 3.2: a table of primes p > k/3 with k/p not solvable for
8 ≤ k ≤ 18 (none for k = 5, 6, 7).

References [4]-[6] of the paper (p. 6, verbatim):

> [4] G. Palamà, Su di una congettura di Sierpiński relativa alla possibilità in numeri naturali della
> 5/n = 1/x_1 + 1/x_2 + 1/x_3, Boll. Un. Mat. Ital., 13, 65-72 (1958).
> [5] W. Sierpiński, Sur les décompositions de nombres rationnels en fractions primaires, Mathesis 65, 16-32
> (1956).
> [6] B. Stewart, Theory of Numbers, 2nd ed., 198-207, (New York, 1964).

## What it means for this project

- It is the best source I could read for the statement attributed to Stewart: unsolvable prime p forces
  p ≡ 1 (mod 278460); solvable for all primes p < 1,057,438,801. Webb gives no proof and no further detail.
  See `refs/stewart-1964-theory-of-numbers.md` for the oddity that 1057438801 is not 1 mod 278460.
- Theorem 2.2 is a tool for searches at a prime p with numerator 5: the least denominator x satisfies
  p/5 < x ≤ (2p + 2)/5, and x ≤ 2p/5 except in the two named cases. Together with Lemma 2.1 (two-term
  decompositions by a pair of divisors) this is the search the paper describes.
