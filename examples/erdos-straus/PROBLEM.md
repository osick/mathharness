# Is 4/n always a sum of three unit fractions?

## The question

The Erdős–Straus conjecture (1948): for every integer $n \ge 2$ there are positive integers $x, y, z$ with

$$\frac{4}{n} = \frac{1}{x} + \frac{1}{y} + \frac{1}{z}.$$

The three denominators need not be distinct. Is this true for every $n$?

## What would count as an answer

A proof for every $n \ge 2$, or an $n$ with a proof that it has no such representation.

Worth having on the way:

- a reduction of the conjecture to an explicit, smaller set of $n$ (residue classes, primes), with a proof;
- a new infinite family of $n$ for which a representation is given by a formula;
- a statement of exactly where the elementary identities stop working, and why.

A computer search that finds representations up to some bound is a sanity check, not an answer.

## What is known

- Identities in $n$ settle most residue classes; Mordell showed that the conjecture holds unless
  $n \equiv 1, 121, 169, 289, 361, 529 \pmod{840}$ (L. J. Mordell, *Diophantine Equations*, Academic Press,
  1969, Chapter 30).
- No polynomial identity can settle a residue class that contains a perfect square, such as $n \equiv 1
  \pmod{24}$ (same chapter; see also A. Schinzel's remark there).
- The conjecture has been verified by computer for all $n \le 10^{17}$ (S. E. Salez, *The Erdős–Straus
  conjecture: new modular equations and checking up to $N = 10^{17}$*, arXiv:1406.6307, 2014).

## Out of scope

Variants with $5/n$ (Sierpiński) or with negative denominators.
