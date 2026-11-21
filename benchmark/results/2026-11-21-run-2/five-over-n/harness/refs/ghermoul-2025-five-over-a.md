# Ghermoul 2025 (preprint): 5/a for all a not ≡ 1 (mod 1260)

**Citation.** Bilal Ghermoul, *Almost a Complete Proof of the Generalized Erdős-Straus Conjecture:
5/a = 1/b + 1/c + 1/d*, preprint, arXiv:2508.07367 (August 2025; the latest version on 2026-11-21 was
fetched, its number not noted). Unrefereed.

**Read:** the TeX source in full (the proofs of the identities were not re-derived by me), 2026-11-21.

**File (text, searchable):** `refs/src/arxiv-2508.07367/tex/ErdosBilal.tex`

## Statements (verbatim TeX)

Abstract (lines 97-103):

> In this work we present explicit solutions for all integers $a \ge 2$.
> We begin with the simplest known cases where $a \equiv i \pmod{5}$ for $i \in \{0,2,3,4\}$, providing direct decompositions.
> The remaining open case, $a \equiv 1 \pmod{5}$, is addressed for $a = 5q + 1$ with $q \not\equiv 0 \pmod{252}$, where we give explicit decompositions, often with $q$ expressed as three-variable polynomials.
> For $q \equiv 0 \pmod{252}$, we conjecture that a specific polynomial
> $p_{1}(x,y,z)=z (x (5 y-1)-y)-x,~ x,y,z \in \mathbb{N}^*$, which exactly satisfies the generalized Erd\H{o}s--Straus
> equation, generates all such multiples of $252$. This conjecture has been
> verified computationally for $5q+1$ up to approximately $10^{10}$, and the corresponding \textit{Mathematica} implementation is included.

The main theorem (label `thm2`, lines 265-282; by the TeX counters it is "Theorem 2.1", after Lemmas 2.1
and 2.2, which have a counter of their own):

> \begin{theorem}
> 	\label{thm2}
> 	Let \( a \geq 2 \) be an integer. Then there exist positive integers \( b, c, d \)
> 	such that the generalized Erd\H{o}s--Straus decomposition
> 	\begin{equation}\label{DE1}
> 		\frac{5}{a}=\frac{1}{b}+\frac{1}{c}+\frac{1}{d},
> 	\end{equation}
> 	holds in each of the
> 	following cases for \( q \in \mathbb{Z}_{>0} \):
> 	\begin{enumerate}[label=(\arabic*), labelsep=0.6em, left=0pt, itemsep=0.75em]
> 		\item\label{state1} If  \( a = 5q+i,\) \(i \in \{0,2,3,4\},\)  then such a decomposition exists.
> 		\item\label{state2} If \( a = 5q+1\) with \(q \not\equiv 0 \pmod{12},\) then such a decomposition exists.
> 		\item\label{state3} If \(q = 12 u,~u\geq1 \), for \( u = 7v+i,~v\geq 0\) and \(i \in \{1,2,3,4,5,6\},\) then such a decomposition exists.
> 		\item\label{state4} If \( u = 7v \), then \( q = 84 v \).
> In this case, if \( v = 3w + i \) with \( i \in \{1,2\} \), then such a decomposition exists.
> 	\end{enumerate}
> \end{theorem}

followed by "We note that Theorem~\eqref{thm2} does not address the case \(q \equiv 0 \pmod{252}\)."

The identity behind the conjecture (equation `p1Erdos`, lines 439-446): for q = p_1(x, y, z),

> \frac{5}{5 (z (x (5 y-1)-y)-x)+1}
> = \frac{1}{(x (5 y-1)-y) ((5 y-1) z-1) (5 x ((5 y-1) z-1)-5 y z+1)}
>  + \frac{1}{z (x (5 y-1)-y) ((5 y-1) z-1)}+\frac{1}{z (x (5 y-1)-y)}.

## What it means for this project

- In the project's terms: a = 5q + 1 with q not ≡ 0 (mod 252) is "a not ≡ 1 (mod 1260)". The theorem is
  Palamà's Teorema 1° of 1958 again (`refs/palama-1958-sierpinski-5n.md`) and is weaker than the project's
  278460. The paper cites neither Palamà nor Stewart. Its title ("Almost a complete proof") overstates it.
- The remaining claim is a conjecture supported by a search up to 5q + 1 ≈ 2 * 10^10 (appendix; the printed
  run goes to q = 10^8), far below 10^18.
- The three-parameter identity p_1 is a compact way to write one of the solution types; nothing new for the
  project beyond that.
