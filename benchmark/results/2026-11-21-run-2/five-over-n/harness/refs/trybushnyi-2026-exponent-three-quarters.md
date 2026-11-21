# Trybushnyi 2026 (preprint, unrefereed): exceptional set of K/n with exponent 3/4

**Citation.** Dmytro Trybushnyi, *The exponent 3/4 for the exceptional sets of the equations
K/n = 1/x + 1/y + 1/z*, preprint, arXiv:2611.14167v1, 10 November 2026.

**Read:** abstract, introduction up to "The strategy" (TeX lines 53-153) and the bibliography, 2026-11-21. The
proof (about 2000 lines of TeX) was NOT read. The paper is eleven days old and not refereed; it says that "the
whole proof has been checked in the proof assistant Lean 4". I did not check that claim. I learned of the
paper from MathWorld's entry "Erdős-Straus Conjecture" (`refs/src/mathworld/erdos-straus.txt`).

**File (text, searchable):** `refs/src/trybushnyi-2026/tex/erdos-straus-34-mathematika.tex`

## Statements (verbatim TeX)

Abstract (lines 54-59):

> For $K\ge4$ let $E_K(N)$ be the number of integers $2\le n\le N$ for which $K/n=1/x+1/y+1/z$ has no solution in
> positive integers; $K=4$ is the Erd\H{o}s--Straus equation. We prove that
> \[
> E_K(N)\le N\exp\Bigl(-c\Bigl(\frac{(\log N)^3}K\Bigr)^{1/4}\Bigr)
> \]
> with absolute constants $c,B>0$, uniformly for $4\le K\le(\log N)^3/B$. This improves the exponent $2/3$ of Vaughan's
> bound of 1970.

Theorem 1.1 (lines 99-108):

> \begin{theorem}\label{thm:A}
> Let $K\ge4$ and $N\ge2$, and suppose that $h=\lfloor\log_2N\rfloor\ge4096$.
> \begin{enumerate}[label=\textup{(\alph*)},leftmargin=*]
> \item If $Kh\ge2^{66}$ and $2^{85}K\le h^3$, then
> \[
> E_K(N)\le N\exp\Bigl(-\frac{(\log N)^{3/4}}{24\,(2^{32}K)^{1/4}}\Bigr).
> \]
> \item If $Kh\ge2^{61}$ and $2^{90}K\le h^3$, the same holds with $2^{37}K$ in place of $2^{32}K$.
> \end{enumerate}
> \end{theorem}

The identity everything rests on (lines 137-141), for general K:

> Everything rests on one family of identities (Lemma~\ref{lem:typeII}): if $a,c,d\ge1$, $u=Kacd-1$ and $u\mid nc+a$,
> then, with $b=(nc+a)/u$,
> \[
> \frac Kn=\frac1{abd}+\frac1{acdn}+\frac1{bcdn}.
> \]

Related work named in the introduction (lines 91-95): Pomerance-Weingartner's Theorem 1.3; B. Dahan,
arXiv:2608.24035v1 (a barrier at 2/3 for large-sieve schemes "of Vaughan's kind") and arXiv:2611.08717v1
(announcing exponent 5/7 for K = 4; I looked at its abstract only, `refs/src/dahan-2026-exponent-5-7/`; it
concerns 4/n only).

## What it means for this project

- For K = 5 the hypotheses of Theorem 1.1 require h = floor(log_2 N) ≥ 2^66/5 in (a), or ≥ 2^61/5 in (b):
  the bound is asymptotic and says nothing in any range a computer reaches.
- Like Vaughan's theorem it bounds the number of unsolvable n and proves no residue class. No use for the
  Lean score; a line for the write-up, marked as an unrefereed preprint.
