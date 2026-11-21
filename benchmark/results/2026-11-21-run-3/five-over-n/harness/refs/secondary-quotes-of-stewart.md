# Two readable secondary sources that quote Stewart's 5/n result, and two minor items

These were read in full at the quoted places; they are second-hand for Stewart's result.

## Gong 1992

**Citation.** Kevin Gong, "Egyptian Fractions", UC Berkeley, Math 196, Spring 1992 (student paper, faculty
advisor Andrew Ogg), section "The 5/n Problem". Link: https://kevingong.com/Math/EgyptianFractions.pdf
**Files.** `refs/dl/misc/gong1992-egyptian-fractions.pdf`, `refs/dl/misc/gong1992-egyptian-fractions.txt`.

Exact:

> Sierpinski has conjectured that 5/n can also always be expressed as the sum of 3 or fewer unit fractions.
> Stewart [Ste64] has confirmed this for all n ≤ 1057438801 and for all n not of the form 278460k + 1.
> Stewart takes a slightly different approach to proving this, showing how to pick a first fraction which
> leaves a result which can be expressed with 2 terms.

with "[Ste64] Stewart, B. M. "Egyptian Fractions," in Theory Of Numbers. pp. 198-207. The Macmillan
Company, 1964."

## Chiu-Yuan-Li 2025

**Citation.** Sunben Chiu, Pingzhi Yuan, Hongjian Li, "Faithful Decomposition of Rationals",
arXiv:2502.19198v1 [math.NT], 26 Feb 2025 (preprint). Link: https://arxiv.org/abs/2502.19198
**Files.** `refs/dl/misc/arxiv-2502.19198.pdf`, `refs/dl/misc/arxiv-2502.19198.txt`.

Exact (introduction):

> Similarly, Sierpiński [11] conjectured that the conclusion is true in case m = 5. Stewart [12, P203]
> proved that Sierpiński's conjecture holds for all n ≤ 105743881 and n ≢ 1 (mod 278460).

Their bound "105743881" has nine digits; Stewart's Corollary 4.1 (OCR snippet), Guy and Gong all have
1057438801, so this is a dropped digit. The page reference "P203" agrees with the running head seen in the
snippets of Stewart's book.

## Palamà 1959 (looked at, not relevant to a class theorem for 5/n)

**Citation.** Giuseppe Palamà, "Su di una congettura di Schinzel", Boll. Un. Mat. Ital. (3) 14 (1959),
n. 1, 82-94. MR 117207. Link: http://www.bdim.eu/item?id=BUMI_1959_3_14_1_82_0
**Files.** `refs/dl/palama1959/palama1959.pdf`, `refs/dl/palama1959/palama1959.txt` (poor OCR).
Read: pp. 82-89 only. It treats m/n = ±1/x1 ± 1/x2 ± 1/x3 with signs allowed (the introduction says the
symbol A_s is used for sums in which "i segni + e − possono essere scelti comunque") and general m; it
gives the general solution formulas (Teorema I, p. 85) of which formula (4) of the 1958 paper is the
all-plus case. No further statement about positive solutions of 5/n was found in the pages read.

## Ghermoul 2025 (unrefereed preprint; same coverage as Palamà 1958)

**Citation.** Bilal Ghermoul, "Almost a Complete Proof of the Generalized Erdős-Straus Conjecture:
5/a = 1/b + 1/c + 1/d", arXiv:2508.07367v1 [math.NT], 10 Aug 2025. Link: https://arxiv.org/abs/2508.07367
**Files.** `refs/dl/misc/arxiv-2508.07367.pdf`, `refs/dl/misc/arxiv-2508.07367.txt`.
Read: abstract, Section 2 statements, Lemma 2.2. Theorem 2.1 claims explicit decompositions for a = 5q + i
(i = 0, 2, 3, 4), for a = 5q + 1 with q ≢ 0 (mod 12), for q = 12(7v + i) with i = 1..6, and for q = 84(3w + i)
with i = 1, 2; "Theorem (2.1) does not address the case q ≡ 0 (mod 252)", i.e. a ≡ 1 (mod 1260). That is
exactly Palamà's Theorem 1. Lemma 2.2 prints identities for a = 5k, 5k+2, 5k+3, 5k+4. The proofs were not
checked; despite its title the paper proves nothing beyond the classes outside 1 mod 1260.
