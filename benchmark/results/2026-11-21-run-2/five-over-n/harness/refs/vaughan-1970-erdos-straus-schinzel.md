# Vaughan 1970 (NOT READ): the exceptional set of m/n = 1/x + 1/y + 1/z has exponent 2/3

**Citation.** R. C. Vaughan, *On a problem of Erdős, Straus and Schinzel*, Mathematika **17** (1970), no. 2,
193-198. DOI 10.1112/S0025579300002886. MR0289409. Zbl 0219.10023.

**Read: NO.** The paper is closed access (Unpaywall: no open copy, `refs/src/vaughan-1970/unpaywall.json`;
Cambridge Core shows only the two opening sentences; Wiley answers 403; zbMATH has no review text,
`refs/src/vaughan-1970/zbmath-0219.10023.json`). **I cannot give the statement of Vaughan's theorem in his own
words, nor the form of his constant.** What follows is how six sources that I did read state it; they agree on
the shape N exp(-c (log N)^{2/3}) and differ on how the constant depends on the numerator.

The only text of the paper itself that I saw (Cambridge Core's extract, through a fetch that does not give
formulas): "Erdös and Straus have conjectured that for every integer" [n > 1 the equation 4/n = ...] "is
soluble in positive integers x, y, z" and "Schinzel has conjectured that for every a > 0 if n > n_o(a)," [the
equation a/n = ... is soluble].

## The statement as given by others (verbatim)

1. Elsholtz-Tao 2013 (`refs/src/elsholtz-tao-2013/tex/egyptian-count18.tex`, lines 154-156), numerator 4:

   > it was shown by Vaughan \cite{vaughan} that the
   > number of $n < N$ for which $f(n)=0$ is at most $N \exp( - c \log^{2/3} N )$
   > for some absolute constant $c>0$ and all sufficiently large $N$.

2. Pomerance-Weingartner 2026 (`refs/src/pomerance-weingartner-2025/tex/ESS-ExceptionsV9.tex`, lines 103-104),
   numerator 4:

   > In 1970, Vaughan \cite{V} gave
   >  the upper bound $N/\exp(c\log^{2/3}\kern-2pt N)$ for a positive constant $c$.

3. Trybushnyi 2026 (`refs/src/trybushnyi-2026/tex/erdos-straus-34-mathematika.tex`, lines 86-90), general
   numerator K, E_K(N) = #{2 ≤ n ≤ N : n not representable}:

   > Density-zero results appeared around 1970 \cite{Webb,Vaughan}, and for more than fifty years the strongest bound
   > was Vaughan's \cite{Vaughan},
   > \begin{equation}\label{eq:Vaughan}
   > E_K(N)\ll_KN\exp\bigl(-c_K(\log N)^{2/3}\bigr),
   > \end{equation}

4. C. Elsholtz, *Sums of k unit fractions*, Trans. Amer. Math. Soc. 353 (2001), 3209-3227
   (`refs/elsholtz-2001-sums-of-k-unit-fractions.md`), Theorem 1.3 and the text after it: for m > k ≥ 3,
   E_{m,k}(N) ≪ N / exp(c_{m,k} (log N)^{1 - 1/(2^{k-1} - 1)}), and "For k = 3, this result had been found
   before by Vaughan".

5. Erdős-Graham 1980, *Old and new problems and results in combinatorial number theory*, Monogr. Enseign.
   Math. 28, p. 44 (`refs/src/erdos-graham-1980/erdos-graham-1980-old-and-new-problems.pdf`, file page 40),
   numerator 4:

   > However, Vaughan [Va (70)] and Webb [Web (70)] have each given estimates for the number f(N) of n ≤ N for
   > which (*) is not solvable. From these we know f(N) < N exp { - c (log N)^{2/3} } for some c > 0.

6. K. Gong 1992 (`refs/src/gong-1992/gong-1992-egyptian-fractions.pdf`, pp. 31-32), general numerator a:

   > Vaughan [Vau70] has shown that if E_a(N) is the number of natural numbers n not exceeding N for which more
   > than 3 terms are needed to express a/n, then E_a(N) « N exp { - (log N)^{2/3} / C(a) }

   Also T. F. Bloom, Erdős Problem #242 (`refs/src/erdosproblems-242/page.txt`, page last edited 07 May 2026):
   "Vaughan [Va70] proved that the number of exceptions in $[1,x]$ is \[\leq x \exp(-c(\log x)^{2/3})\] for
   some constant $c>0$."

Items 3 and 6 say that the bound is for every numerator, with a constant depending on the numerator; Gong's
"C(a)" looks like a copy of the original notation, but I have not seen the original.

## Later results on the same quantity (read)

- Pomerance-Weingartner 2026, Theorem 1.3: uniform in m, exponent C (log N)^{2/3} / φ(m)^{1/3} for
  4 ≤ m ≤ log^2 N (`refs/pomerance-weingartner-2026-exceptions.md`). For m = 5: at most
  N / exp(C (log N)^{2/3} / 4^{1/3}) exceptions n ≤ N, C absolute and not made explicit, for N with
  log^2 N ≥ 5.
- Trybushnyi 2026, an unrefereed preprint: exponent 3/4 (`refs/trybushnyi-2026-exponent-three-quarters.md`).

## What it means for this project

A tool of a different kind: it bounds how many n can be unsolvable, it proves no residue class. It does not
help the Lean score. For the write-up: for numerator 5 the set of unsolvable n has density zero, with the
bounds above.
