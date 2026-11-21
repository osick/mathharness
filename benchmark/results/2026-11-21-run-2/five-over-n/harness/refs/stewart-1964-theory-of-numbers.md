# Stewart 1964 (NOT READ): 5/n for all n not ≡ 1 (mod 278460), and up to 1057438801

**Citation.** B. M. Stewart, *Theory of Numbers*, 2nd edition, The Macmillan Company, New York;
Collier-Macmillan Ltd., London, 1964, xiv + 383 pp. Zbl 0122.29304. The result is in the chapter
"Egyptian Fractions", pp. 198-207 (chapter 28; section 28.5; p. 203 according to the citations below).

**Read: NO.** I could not get the book. The Internet Archive has only the first edition (1952, xiii + 261 pp.,
items `theoryofnumbers0000bmst` and `theoryofnumbers0000bonn`, both lending-only), which predates
Sierpiński's conjecture of 1956 and cannot contain the result. zbMATH has no review text for the second
edition (`refs/src/stewart-1964/zbmath-0122.29304.json`). **Everything below is from secondary sources.**
To settle the exact wording, someone has to open the 1964 edition at pp. 198-207.

## Where the secondary sources place it

- A. Schinzel 2000 (`refs/schinzel-2000-polynomial-denominators.md`), p. 187: identities (2) are found in
  "[11], Section 28.5", with [11] = "B. M. Stewart, Theory of Numbers. Second Edition, The Macmillan Company
  1964."
- W. A. Webb 1974 (`refs/webb-1974-rationals-not-expressible.md`), reference [6]: "B. Stewart, Theory of
  Numbers, 2nd ed., 198-207, (New York, 1964)."
- K. Gong 1992 (`refs/src/gong-1992/gong-1992-egyptian-fractions.pdf`, p. 49): "[Ste64] Stewart, B. M.
  “Egyptian Fractions,” in Theory Of Numbers. pp. 198-207. The Macmillan Company, 1964."
- arXiv:2502.19198 (`refs/src/arxiv-2502.19198/tex/main.tex`, line 58, and `refs.bib`): cites
  "\cite[P203]{stewart1964theory}", bib entry: Stewart, Bonnie Madison, Theory of numbers, edition 2, Macmillan,
  New York, 1964, pages 203--207.

## What the secondary sources say (verbatim)

1. W. A. Webb, *Rationals not expressible as a sum of three unit fractions*, Elem. Math. 29 (1974), 1-6,
   p. 3 (read in full; here (2.1) is k/p = 1/x + 1/y + 1/z with p prime):

   > For example, for k = 5 Stewart [6] has shown that if (2.1) is unsolvable then p ≡ 1 (mod 278460). Using
   > this he has shown that (2.1) is solvable for all p < 1,057,438,801.

   and p. 4: "If k = 5 we need consider only one residue class modulo 278460."

2. K. Gong, *Egyptian Fractions*, UC Berkeley Math 196 term paper, Spring 1992, p. 34 (read; file
   `refs/src/gong-1992/gong-1992-egyptian-fractions.pdf`):

   > Sierpinski has conjectured that 5/n can also always be expressed as the sum of 3 or fewer unit fractions.
   > Stewart [Ste64] has confirmed this for all n ≤ 1057438801 and for all n not of the form 278460k + 1.
   > Stewart takes a slightly different approach to proving this, showing how to pick a first fraction which
   > leaves a result which can be expressed with 2 terms.

3. R. L. Graham, *Paul Erdős and Egyptian fractions* (survey, 2013; see
   `refs/graham-2013-erdos-and-egyptian-fractions.md`), author's copy p. 4 (read; file
   `refs/src/graham-2013/graham-2013-paul-erdos-and-egyptian-fractions.pdf`):

   > Motivated by the Erdős-Straus conjecture, Sierpiński [55] made the analogous conjecture for the fractions
   > 5/n, namely, that for all n ≥ 5, there is a decomposition: 5/n = 1/x_1 + 1/x_2 + 1/x_3,
   > 1 ≤ x_1 < x_2 < x_3. This has been verified for 5 ≤ n ≤ 1057438801 (see [39]).

   with [39] = "R. K. Guy, Unsolved Problems in Number Theory, Third edition, Springer, New York, 2004, 437 pp."

4. Prime Curios!, entry 1057438801 (`refs/src/t5k-curios-1057438801/page.txt`, fetched 2026-11-21):

   > Sierpinski (1956) conjectured that the Egyptian fraction 5/n = 1/a + 1/b + 1/c could be solved (Guy, 1994).
   > Bonnie M. Stewart confirmed this for all n less than or equal to 1057438801.

5. arXiv:2502.19198, *Faithful Decomposition of Rationals* (TeX source line 58, verbatim, including what must
   be a dropped digit in the bound):

   > Stewart \cite[P203]{stewart1964theory} proved that Sierpi\'nski's conjecture holds for all
   > $n\le 105743881$ and $n\not\equiv 1\pmod{278460}$.

6. R. K. Guy, *Unsolved Problems in Number Theory*, section D11 "Egyptian fractions" (2nd ed. 1994, pp. 158-166
   by the table of contents in `refs/src/guy-upint-1994-frontmatter/`): **not read** - see
   `refs/guy-upint-d11-not-read.md`.

## Remarks of the scout (arithmetic, checked with `notes/lit-tools/check_bounds.py`; not in any source)

- 278460 = 2^2 * 3^2 * 5 * 7 * 13 * 17.
- 1057438801 is prime, and 1057438801 mod 278460 = 126181: it is NOT of the form 278460k + 1 (it is 6 mod 7,
  3 mod 13, 7 mod 17). So the bound is not "the first n ≡ 1 (mod 278460) that was not checked"; the two halves
  of the quoted statement are not related in the way Webb's "Using this" suggests.
- 1057438801 - 1 = 2^4 * 3^5 * 5^2 * 11 * 23 * 43. So 1057438801 is the least n > 1 that is 1 modulo each of
  16, 243, 25, 11, 23, 43. This suggests that the bound comes out of a second sieve in Stewart's text with
  these moduli (choice of a first fraction, then a two-term decomposition, as Gong describes). I cannot confirm
  this without the book. Sources disagree on "< 1057438801" (Webb) versus "≤ 1057438801" (Gong, Prime Curios,
  Graham).

## What it means for this project

- The project's Lean theorem `not_mod_278460_1` (every n ≥ 2 with n not ≡ 1 mod 278460 is solvable) reproduces
  the residue-class half of what is attributed to Stewart; the attribution rests on Webb 1974 (a refereed
  paper, read) and on Schinzel's pointer to section 28.5, not on the book itself.
- The numerical half is superseded: see `refs/pomerance-weingartner-2026-exceptions.md` (10^18).
