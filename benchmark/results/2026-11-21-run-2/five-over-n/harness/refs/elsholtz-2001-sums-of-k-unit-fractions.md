# Elsholtz 2001: Schinzel's conjecture stated; Vaughan's bound as the case k = 3

**Citation.** Christian Elsholtz, *Sums of k unit fractions*, Transactions of the American Mathematical
Society **353** (2001), no. 8, 3209-3227. DOI 10.1090/S0002-9947-01-02782-9. Open access at the AMS:
https://www.ams.org/journals/tran/2001-353-08/S0002-9947-01-02782-9/S0002-9947-01-02782-9.pdf

**Read:** pp. 3209-3214 (sections 1-4 and the statement of Theorem 5.1), 2026-11-21. The rest not read.

**Files.**
- The paper: `refs/src/elsholtz-2001/elsholtz-2001-sums-of-k-unit-fractions.pdf`
- This file is the text copy; passages typed from the pages.

## Passages (verbatim)

Abstract:

> Erdős and Straus conjectured that for any positive integer n ≥ 2 the equation 4/n = 1/x + 1/y + 1/z has a
> solution in positive integers x, y, and z. Let m > k ≥ 3 and
> E_{m,k}(N) = | { n ≤ N | m/n = 1/t_1 + ... + 1/t_k has no solution with t_i ∈ N } | .
> We show that parametric solutions can be used to find upper bounds on E_{m,k}(N) where the number of
> parameters increases exponentially with k. This enables us to prove
> E_{m,k}(N) ≪ N exp( - c_{m,k} (log N)^{1 - 1/(2^{k-1} - 1)} ) with c_{m,k} > 0.
> This improves upon earlier work by Viola (1973) and Shen (1986), and is an "exponential generalization" of
> the work of Vaughan (1970), who considered the case k = 3.

Page 3210:

> Conjecture 1.2 (Schinzel, [Sie56]). For all integers m ≥ 4 there exists N_m such that for all integers
> n ≥ N_m there exists a solution of m/n = 1/x + 1/y + 1/z in positive integers x, y and z.

> Theorem 1.3. For any fixed k ≥ 3 and m > k the following upper bound holds, with a positive constant c_{m,k},
> E_{m,k}(N) ≪ N / exp( c_{m,k} (log N)^{1 - 1/(2^{k-1} - 1)} ).

> For k = 3, this result had been found before by Vaughan, (see [Vau70]). Proofs of Vaughan's result can also
> be found in the books by Narkiewicz (see [Nar86]) and Schwarz (see [Sch74]).

Page 3211, the starting point attributed to Vaughan for k = 3:

> m/n = 1/(x_12 x_13 x_123) + 1/(n x_12 x_23 x_123) + 1/(n x_13 x_23 x_123).

## What it means for this project

- For k = 3, m = 5 the theorem reads E_{5,3}(N) ≪ N / exp(c (log N)^{2/3}): a refereed statement of the
  Vaughan-type bound for numerator 5, with an unspecified constant c = c_{5,3} > 0.
- It names two books with proofs of Vaughan's theorem (Narkiewicz 1986, Schwarz 1974), in case the original
  cannot be had. I did not look at them.
