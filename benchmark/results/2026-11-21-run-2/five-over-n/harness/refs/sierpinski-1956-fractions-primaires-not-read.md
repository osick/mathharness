# Sierpiński 1956 (NOT READ): the source of the 5/n conjecture and of Schinzel's conjecture

**Citation.** W. Sierpiński, *Sur les décompositions de nombres rationnels en fractions primaires*, Mathesis
**65** (1956), 16-32. MR0078385. Zbl 0075.03302. Reprinted in: W. Sierpiński, Oeuvres choisies, T. I,
169-184, Varsovie 1974 (reprint data as given by Schinzel 2000, reference [10]).

**Read: NO.** I found no copy online. Also not read: W. Sierpiński, *Elementary Theory of Numbers*
(Monografie Matematyczne 42, Warszawa 1964; 2nd ed. revised by A. Schinzel, North-Holland/PWN 1988), where I
expected a passage on 4/n and 5/n (the second edition is reference [Sie] of arXiv:1010.2035); the Polish
Virtual Library of Science (matwbn.icm.edu.pl) answered 403 to my
requests and the Internet Archive copy (`elementarytheory0000wacl`) is lending-only.

## What sources that I read say about it (verbatim)

- zbMATH review by E. Härtter, Zbl 0075.03302 (`refs/src/sierpinski-1956/zbmath-api.json`; German). It defines
  𝔄_s as the set of rationals m/n representable as a sum of s terms ±1/x_i and says:

  > \textit{A. Schinzel} sprach die Vermutung aus, daß es zu beliebigem natürlichem \(m\) ein \(k_m\) gibt, so daß für \(n > k_m\) die Zahlen \(\frac{m}{n}\in \mathfrak A_3\) sind. Diese Hypothese wird hier für \(m = 18\) mit \(k_m= 23\) verifiziert (Beweis von A.Schinzel).

  The review does not mention the special case 5/n with positive terms. Note that in the review Schinzel's
  conjecture is about sums WITH SIGNS (the set 𝔄_3).
- G. Palamà 1958, p. 65 (`refs/palama-1958-sierpinski-5n.md`): Sierpiński "ha congetturato che la (1) è
  possibile in numeri naturali [...] qualunque sia l'intero e positivo n > 1 ed ha verificato tale sua
  congettura per tutti i numeri naturali ≤ 1000."
- A. Schinzel 2000, p. 187 (`refs/schinzel-2000-polynomial-denominators.md`): "Sierpiński [10] has made an
  analogous conjecture concerning 5/n and the writer has conjectured that for every positive integer m the
  equation (1) is solvable in positive integers x_1, x_2, x_3 for all integers n > n_0(m) (see [10], p. 25)."
- Erdős-Graham 1980, p. 44 (`refs/src/erdos-graham-1980/erdos-graham-1980-old-and-new-problems.pdf`, file page
  40): "More generally, it has been conjectured by Schinzel and Sierpiński [Sie (56)] that the equation
  a/n = 1/x + 1/y + 1/z is always solvable for n > n_0 (a). Schinzel also conjectured that for every a ≥ 1
  there is an n (a) such that all fractions a/n with n ≥ n (a) can be written in the form
  a/n = 1/x ± 1/y ± 1/z with x, y and z positive integers. At present this has been proved for all a ≤ 40 (see
  [Str-Sub (xx)]) although there is no infinite class of a's for which it is known to hold."

## What it means for this project

Only attribution: the conjecture of PROBLEM.md is Sierpiński's (1956), verified by him for n ≤ 1000 according
to Palamà; the general conjecture for m/n, n > n_0(m), is Schinzel's, on p. 25 of the same paper according to
Schinzel himself.
