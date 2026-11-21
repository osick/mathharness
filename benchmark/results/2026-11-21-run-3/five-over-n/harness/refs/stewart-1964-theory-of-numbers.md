# Stewart 1964 - exceptions to 5/n must be n = 278460K + 1; no exception below 1,057,438,801

**Citation.** B. M. Stewart, Theory of Numbers, 2nd edition, The Macmillan Company, New York;
Collier-Macmillan, London, 1964. Chapter 28 "Egyptian Fractions" (pp. 198-207 according to Stewart-Webb
1966 and Gong 1992), Section 28.5 "The Erdős and Sierpiński conjectures" (running head "Section 28.5] The
Erdös and Sierpinski Conjectures 203" and page number "204" appear in the snippets), Theorem 4 and
Corollary 4.1 of that chapter.

**Link.** https://archive.org/details/theoryofnumbers0000unse (Internet Archive scan, 1964; lending
library, not downloadable).

**NOT READ IN FULL.** The book could not be obtained. What is below are **OCR snippets returned by the
Internet Archive's public full-text search** restricted to that scan, each a fragment of about one line
around the search words. They are OCR text: "(28./)" is the book's "(28.1)", "Erdés" is "Erdős", and "<"
may stand for "≤" in print. No page of the book was seen. The tables of the proof (the identities) were
not obtained.

**File.** `refs/dl/stewart1964/ia-snippets.jsonl` - one JSON object per query, with the query and the
snippets exactly as returned (`{{{...}}}` marks the search hit; `//` in my printouts is a line break).
Re-fetch with `code/iafts.py`, e.g.
`python3 -I code/iafts.py 'identifier:theoryofnumbers0000unse AND "correct for every n"' - 30 theoryofnumbers0000unse`.

## Snippets (exact, as returned)

Theorem 4 (statement, assembled from three overlapping snippets):

> "5/n somewhat further than seems to have been done previously. Theorem 4: If there are any integers n >"

> "any integers n > 3 such that a representation for 5/n in the form (28./) requires s > 3, then n must have"

> "5/n in the form (28./) requires s > 3, then n must have the form n = 278460K + 1. Proof: (A) We begin"

So, as far as the snippets show: **Theorem 4: If there are any integers n > 3 such that a representation
for 5/n in the form (28.1) requires s > 3, then n must have the form n = 278460K + 1.** (s is the number of
unit fractions.)

Proof outline:

> "Proof: (A) We begin by establishing a result of Palama which shows that the only possible exceptions have"

> "the only possible exceptions have the form n = 1260E + 1. To save space we shall arrange the results"

> "tabular form. After selecting x we compute A/nx = 5/n — 1/x with A = 5x — n. To the fraction A/nx we apply"

> "A/nx = 5/n — 1/x with A = 5x — n. To the fraction A/nx we apply Theorem 3 by indicating a choice of P and"

> "Conjectures (B) Similarly, we study n = 1260E + 1 with E = 13F + k, (C) ..."

> "Similarly we study n = 1260E + 1 with E = 17G + k. x 51(84G + 5) 102(42G + 5) 204(21G + 4) 204(21G"

> "set E = 221K and assert that the only possible exceptions are those for which n = 1260-221K + 1, which"

> "for which n = 1260-221K + 1, which is the m = 278460K + 1 in Theorem 4. Our original hope was to produce"

> "original hope was to produce an endless list of primes, like 13 and 17, for which all the residue classes"

> "would have a representation with s = 3 for 5/(1260E + 1). For if this hope were realized, then Sierpinski's
> conjecture would be established."

Corollary 4.1:

> "Corollary 4.1: Sierpinski's conjecture is correct for every n in the range 3 < n < 1,057,438,801. Proof: We shall"

> "every n in the range 3 < n < 1,057,438,801. Proof: We shall merely outline the method of proof. When p"

> "outline the method of proof. When p = 23 only the five classes K = 0, 12, 18, 20, 22 resist the method of"

> "When p = 5, only the classes K = 0, 2, 3 remain. When p = 11, only the classes K = 0, 4, 5, 6, 7, 8 remain"

> "90 classes require further investigation. But when p = 19 only K = 0, 2, 3,7, 8, 12, 14 remain; and when"

> "and Corollary 4.1 certainly substantiate Sierpinski's conjecture, yet they by no means provide a proof."

References given in the chapter: "Sierpinski, Mathesis, Vol. 65, 1956, pp. 16-32. G. Palama, Boll. Un. Mat.
Ital., Vol. 13, 1958, pp. 65-72".

## What is and is not established by these snippets

- Stewart's modulus is 278460 = 1260 · 221 = 2^2 · 3^2 · 5 · 7 · 13 · 17, and the only class left is
  n ≡ 1 (mod 278460). This agrees with Guy (refs/guy-upint-d11.md).
- The verification bound is printed as 1,057,438,801; whether the inequalities are strict cannot be told
  from OCR (Guy writes "n ≤ 1057438801").
- The proof of Corollary 4.1 is, in the author's words, only an outline.
- The tables with the identities for E = 13F + k and E = 17G + k (all k ≠ 0) were **not obtained**.

## What it means for the problem

Cited result: every class r mod 278460 with r ≠ 1 is solvable. The witnesses must be rebuilt: Stewart's
method is to choose x, write 5/n − 1/x = A/(nx) with A = 5x − n, and split A/(nx) into two unit fractions
by his Theorem 3 (the two-unit-fraction criterion); this is the same device as formula (4) of Palamà 1958
(refs/palama-1958-sierpinski-5n.md).
