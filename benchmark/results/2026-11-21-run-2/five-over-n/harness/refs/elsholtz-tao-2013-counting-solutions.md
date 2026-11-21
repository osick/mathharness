# Elsholtz-Tao 2013: the residue classes solvable by polynomials (numerator 4), seven families

**Citation.** Christian Elsholtz and Terence Tao, *Counting the number of solutions to the Erdős-Straus equation
on unit fractions*, Journal of the Australian Mathematical Society **94** (2013), no. 1, 50-105.
arXiv:1107.1010.

**Read:** the arXiv TeX source (latest version, fetched 2026-11-21): the part of section 1 from the "Vanishing"
proposition to the remark on other numerators (lines 264-373), section 2 up to the lemma on sizes (lines
487-636) and section 10 "Solutions by polynomials" (lines 1334-1401), in full. I did not see the journal's
typeset version. Numbers: the TeX numbers all theorem-like environments with one counter per section; counting
gives Proposition 1.6 (Vanishing), Proposition 1.9 (Solvable congruences), Remark 1.10, and
Pomerance-Weingartner cite "the seven congruences in [ET, Proposition 1.9]", which agrees.

**File (text, searchable; encoding Latin-1):** `refs/src/elsholtz-tao-2013/tex/egyptian-count18.tex`
(quotations are verbatim TeX; line numbers refer to this file).

**The whole paper is about numerator 4.** For other numerators it has only Remark 1.10 below.

## Passages (verbatim)

Lines 269-283, Proposition 1.6 and the comment on it (f_I, f_II count Type I, Type II solutions of 4/n):

> \begin{proposition}[Vanishing]\label{odd} For any odd perfect square $n$, we have $f_\I(n)=f_\II(n) = 0$.
> \end{proposition}
>
> This observation essentially dates back to Schinzel (see
> \cite{guy}, \cite{mordell}, \cite{schinzel}) and Yamomoto (see \cite{yamamoto})
> and is an easy application of quadratic reciprocity \eqref{quadratic}: [...] it does
> indicate a key difficulty in attacking this conjecture, in that when showing
> that $f_\I(p)$ or $f_\II(p)$ is non-zero, one can only use methods that
> \emph{must necessarily fail} when $p$ is replaced by an odd square such as
> $p^2$, which already rules out many strategies
> (e.g. a finite set of covering congruence strategies, or the circle method).

Lines 340-346, the definition and what was known:

> Finally, we consider (following \cite{mordell}, \cite{schinzel}) the question of finding polynomial solutions to \eqref{xyz}.  Let us call a primitive residue class $n = r \mod q$ \emph{solvable by polynomials} if there exist polynomials $P_1(n), P_2(n), P_3(n)$ which take positive integer values for all sufficiently large $n$ in this residue class (so in particular, the coefficients of $P_1,P_2,P_3$ are rational), and such that
> $$ \frac{4}{n} = \frac{1}{P_1(n)} + \frac{1}{P_2(n)} + \frac{1}{P_3(n)}$$
> for all $n$.

> It is well-known (see \cite{Oblath:1950, mordell}) that any primitive residue class $n = r \mod 840$ is solvable by polynomials unless $r$ is a perfect square.  On the other hand, it is also known (see \cite{mordell}, \cite{schinzel}) that a primitive congruence class $n = r \mod q$ which is a perfect square, cannot be solved by polynomials (this also follows from Proposition \ref{odd}).  The next proposition essentially classifies all solvable primitive congruences.

Lines 348-364, Proposition 1.9 (the first words "Let $q \mod r$" are as in the source; a class r mod q is meant):

> \begin{proposition}[Solvable congruences]\label{res-class} Let $q \mod r$ be a primitive residue class.  If this class is Type I solvable by polynomials, then all sufficiently large primes in this residue class lie in one of a finite number of residue classes from one of following families:
> \begin{itemize}
> \item $\{ n = -f \mod 4ad\}$, where $a,d,f \in \N$ are such that $f|4a^2 d+1$. \cite{nakayama}
> \item $\{ n = -f \mod 4ac \} \cap \{n = -c/a \mod f \}$, where $a,c,f \in \N$ are such that $(4ac,f)=1$. \cite{yamamoto}
> \item $\{ n = -f \mod 4cd \} \cap \{n^2 = -4c^2d \mod f \}$, where $c,d,f \in \N$ are such that $(4cd,f)=1$.
> \item $\{ n = -1/e \mod 4ab \}$, where $a,b,e \in \N$ are such that $e \mid a+b$ and $(e,4ab)=1$. \cite{aigner}, \cite{rosati}
> \end{itemize}
> Conversely, any residue class in one of the above four families is solvable by polynomials.
>
> Similarly, if $q \mod r$ is Type II solvable by polynomials, then all sufficiently large primes in this residue class lie in one of a finite number of residue classes from one of the following families:
> \begin{itemize}
> \item $-e \mod 4ab$, where $a,b,e \in \N$ are such that $e \mid a+b$ and $(e,4ab)=1$. \cite{aigner}
> \item $-4a^2d \mod f$, where $a,d,f \in \N$ are such that $4ad \mid f+1$. \cite{vaughan}, \cite{rosati}
> \item $-4a^2d-e \mod 4ade$, where $a,d,e \in \N$ are such that $(4ad,e)=1$. \cite{nakayama}
> \end{itemize}
> Conversely, any residue class in one of the above three families is solvable by polynomials.
> \end{proposition}

Lines 368-373, Remark 1.10:

> \begin{remark} The results in this paper would also extend (with minor changes)
>   to the more general situation in which the numerator $4$ in \eqref{4pn} is
>   replaced by some other fixed positive integer, a situation considered first
>   by Sierpi\'{n}ski and Schinzel (see e.g. \cite{sierpinski, vaughan,
>     Palama:1958, Palama:1959, Stewart:1964}).
> \end{remark}

Lines 154-157, on Vaughan's theorem (f(n) is the number of solutions of 4/n):

> For instance, it was shown by Vaughan \cite{vaughan} that the
> number of $n < N$ for which $f(n)=0$ is at most $N \exp( - c \log^{2/3} N )$
> for some absolute constant $c>0$ and all sufficiently large $N$.

The proof of Proposition 1.9 is section 10 (lines 1334-1401). Its converse half is a degree count: for large
primes p in the class the solution comes from a point (a, b, c, d, e, f) of the Type I or Type II variety whose
coordinates are polynomials in p on subclasses; from the size bounds of the lemma labelled `size`
("$a(p) c(p) d(p) = O(p)$ and $f(p) = O(p)$" for Type I, "$a(p) c(p) d(p) e(p) = O(p)$" for Type II) at most
one of the relevant coordinates is non-constant, and the cases are gone through one by one.

## What it means for this project

- **Seven families.** For numerator 4 this proposition is the theorem "every polynomial identity (for a
  primitive class) lies in one of 4 + 3 = 7 families of congruence classes". The project's "seven
  one-parameter families" and its unproved bullet "a degree count suggests that the seven families are all
  the polynomial identities of the two types" (`blueprint/residual-class.md`) are the numerator-5 analogue.
  **For numerator 5 this is not a theorem in the literature I found:** the paper proves it for 4 and asserts in
  Remark 1.10 that the results "would also extend (with minor changes)". Section 10 is the template for a
  proof; the definition of "solvable by polynomials" used there (rational coefficients, positive integer
  values for large n, primitive classes, large primes) is the one to copy.
- **No square obstruction for 5.** Proposition 1.6 and the sentence "a primitive congruence class which is a
  perfect square cannot be solved by polynomials" are statements about numerator 4 (quadratic reciprocity
  with the modulus 4ab...). Nothing in this paper transfers them to 5; the project's own identities for
  n ≡ 4 (mod 9) show that they do not transfer. The obstruction that does exist for 5 is the class of 1
  (`refs/schinzel-2000-polynomial-denominators.md`, Theorem 2).
