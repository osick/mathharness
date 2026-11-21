# What reference web pages say about 5/n (all fetched 2026-11-21; secondary, not citable for theorems)

Each page was saved; the text files named below are searchable.

## 1. Wikipedia, "Erdős-Straus conjecture"

English Wikipedia, revision 1383447838 of 2026-11-02T19:08:43Z.
Wikitext: `refs/src/wikipedia-erdos-straus/wikitext.txt`.

**The article does not mention Stewart, 278460, 1057438801 or Palamà anywhere** (searched in the wikitext). It
does not cite Schinzel 2000. On 5/n it has only the first paragraph of the section "Generalizations"
(verbatim wikitext):

> As with fractions of the form <math>\tfrac4n</math>, it has been conjectured that every fraction <math>\tfrac5n</math> (for <math>n>1</math>) can be expressed as a sum of three positive unit fractions. A generalized version of the conjecture states that, for any positive <math>k</math>, all but finitely many fractions <math>\tfrac{k}{n}</math> can be expressed as a sum of three positive unit fractions. The conjecture for fractions <math>\tfrac5n</math> was made by [[Wacław Sierpiński]] in a 1956 paper, which credited the full conjecture to Sierpiński's student [[Andrzej Schinzel]].<ref>{{harvtxt|Sierpiński|1956}}; {{harvtxt|Vaughan|1970}}.</ref>

and, in the next paragraph:

> Even if the generalized conjecture is false for any fixed value of <math>k</math>, then the number of fractions <math>\tfrac{k}{n}</math> with <math>n</math> in the range from 1 to <math>N</math> that do not have three-term expansions must grow only sublinearly as a function of <math>N</math>.<ref name="sparse">{{harvtxt|Webb|1970}}; {{harvtxt|Vaughan|1970}}; {{harvtxt|Li|1981}}; {{harvtxt|Yang|1982}}; {{harvtxt|Ahmadi|Bleicher|1998}}; {{harvtxt|Elsholtz|2001}}.</ref>

The section "Nonexistence of identities" is about 4/n and attributes the obstruction to Mordell (verbatim):

> However, as {{harvtxt|Mordell|1967}} showed, a polynomial identity that provides a solution for <math>n \equiv r \!\!\!\! \pmod{p}</math> can exist only when <math>r</math> is not a [[quadratic residue]] modulo <math>p</math>. [...] More generally, as 1 is a square modulo <math>n</math> for all <math>n>1</math>, there can be no complete covering system of modular identities for all <math>n</math>, because 1 will always be uncovered.{{sfnp|Mordell|1967}}

(Wikipedia's reference: Mordell, Louis J., Diophantine Equations, Academic Press, 1967 [sic], pp. 287-290.)

## 2. Prime Curios!, entry 1057438801

https://t5k.org/curios/page.php/1057438801.html, text in `refs/src/t5k-curios-1057438801/page.txt`:

> 1057438801
> This number is a prime.
> Sierpinski (1956) conjectured that the Egyptian fraction 5/n = 1/a + 1/b + 1/c could be solved (Guy, 1994).
> Bonnie M. Stewart confirmed this for all n less than or equal to 1057438801.

## 3. ProofWiki, "Erdős-Straus Conjecture/Sierpiński Variant"

Text in `refs/src/proofwiki-sierpinski-variant/page.txt`: "It is conjectured that $\dfrac 5 n$ can always be
expressed as the sum of $3$ unit fractions." Sources named there: Sierpiński 1956 (Mathesis 65, pp. 16-32);
D. Wells, Curious and Interesting Numbers (1986, 1997), entry 2/3; Guy 1994. No result is stated.

## 4. MathWorld

"Egyptian Fraction" (`refs/src/mathworld/egyptian-fraction.txt`): "Similarly, Sierpiński (1956) conjectured that
5/n=1/a+1/b+1/c (19) can be solved under the same conditions (Guy 1994)." No bound, no residue class.

"Erdős-Straus Conjecture" (`refs/src/mathworld/erdos-straus.txt`), on 4/n only: "Let E_4(N) count the integers
2<=n<=N for which no such representation exists. Trybushnyi (2026) reports that, for all sufficiently large N ,
E_4(N)<=Nexp(-c(lnN)^(3/4)), where c>0 is an absolute constant." It cites "Guy, R. K. "Egyptian Fractions."
§D11 in Unsolved Problems in Number Theory, 2nd ed. New York: Springer-Verlag, pp. 158-166, 1994."

## 5. T. F. Bloom, Erdős Problem #242

https://www.erdosproblems.com/242 (page last edited 07 May 2026), text in `refs/src/erdosproblems-242/page.txt`:

> Schinzel conjectured (see [Si56] ) the generalisation that, for any fixed $a$, if $n$ is sufficiently large in terms of $a$ then there exist distinct integers $1\leq x<y<z$ such that\[\frac{a}{n} = \frac{1}{x}+\frac{1}{y}+\frac{1}{z}.\]When $a=5$ this conjecture is due to Sierpiński [Si56] . For more background and results on this generalisation see Pomerance and Weingartner [PoWe25] .

> Vaughan [Va70] proved that the number of exceptions in $[1,x]$ is\[\leq x \exp(-c(\log x)^{2/3})\]for some constant $c>0$.

## 6. arXiv:2502.19198, "Faithful Decomposition of Rationals"

TeX source `refs/src/arxiv-2502.19198/tex/main.tex`, line 58 (the paper is on another subject; this is its
introduction):

> Similarly, Sierpi\'nski \cite{sierpinski1956decompositions} conjectured that the conclusion is true in case $m=5$. Stewart \cite[P203]{stewart1964theory} proved that Sierpi\'nski's conjecture holds for all $n\le 105743881$ and $n\not\equiv 1\pmod{278460}$.

("105743881" is as printed there; every other source has 1057438801.)

## Summary

On the web, the pair "n ≤ 1057438801 and all n not of the form 278460k + 1" traces back to Stewart's book
through Guy's section D11 (not read, `refs/guy-upint-d11-not-read.md`) and Webb 1974 (read,
`refs/webb-1974-rationals-not-expressible.md`). None of these pages reports the bound 10^18 of
Pomerance-Weingartner except, by reference, Erdős Problem #242.
