# Referee report: `identity-positivity`

Reviewed blind, from the packet only (statement, proof, the two statements it may use). Scratch computation:
`notes/review/identity-positivity-20261121T113424Z-search.py` (my own file, written for this review).

## Statement in my words

Fix rationals $W > 0$ and $\rho$ and the linear polynomial $n = Wk + \rho \in \mathbb{Q}[k]$. A polynomial is
"eventually positive" (e.p.) if it is non-zero and its leading coefficient is positive.

*Type two.* For all e.p. $c_1, c_2, q, s \in \mathbb{Q}[k]$: if $n s + c_1 + c_2 = 5 c_1 c_2 q s$ holds as an
identity in $\mathbb{Q}[k]$, then for every real $\kappa$ with $n(\kappa) > 0$ all four values
$c_1(\kappa), c_2(\kappa), q(\kappa), s(\kappa)$ are strictly positive.

*Type one.* For all e.p. $c_1, c_2, q, s \in \mathbb{Q}[k]$ and every $t \in \mathbb{Q}[k]$ (no sign condition
on $t$): if $c_1 t = c_2 + s$ and $n t + 1 = 5 c_2 q s$ hold as identities in $\mathbb{Q}[k]$, then for every
real $\kappa$ with $n(\kappa) > 0$ all five values $c_1(\kappa), c_2(\kappa), q(\kappa), s(\kappa), t(\kappa)$
are strictly positive.

So: a sign condition at $+\infty$ only (leading coefficients), together with the identity, forces positivity on
the whole open half-line $\{\kappa \in \mathbb{R} : \kappa > -\rho/W\}$. There is no bound on the degrees in the
hypotheses; the quantification is over all polynomials and all real $\kappa$ in the half-line. The statement is
clear and I can restate every quantifier, so no gap in the statement itself. The two listed statements
(`type-one`, `type-two`) are only named as the source of the equations; the proof does not use them.

## Attempts to break it

1. **Exhaustive search, type two, not using the proof's degree analysis.** For given $(n, c_1, c_2)$ every
   solution $(q, s) \in \mathbb{Q}[k]^2$ of the identity is obtained from $e = 5c_1c_2q - n$, $e s = c_1 + c_2$:
   $e = \lambda d$ with $d$ a monic divisor of $c_1 + c_2$ in $\mathbb{Q}[k]$, and $c_1 c_2 \mid n + \lambda d$
   is a linear condition on $\lambda$. The script enumerates all 685440 combinations of 21 polynomials $n$
   ($W \in \{1/2, 1, 5\}$, $\rho \in \{-3, -1, -1/2, 0, 1/2, 1, 4\}$) with unordered pairs from 255 e.p.
   polynomials $c_1, c_2$ (all of degree $\le 2$ with leading coefficient in $\{1/5, 1/2, 1, 2\}$ and other
   coefficients in $\{-2, -1, -1/2, 0, 1/2, 1, 2\}$, and the 27 monic cubics with coefficients in
   $\{-1, 0, 1\}$), produces all $(q, s)$ (a free $\lambda$ is sampled at 12 values of both signs), re-checks
   the identity directly, and decides positivity on $n > 0$ exactly (Sturm sequence over $\mathbb{Q}$,
   cross-checked against a closed form for degree $\le 2$ and against sampled values).
   Outcome: 3686 identities satisfy the hypotheses; **0 counterexamples**. The degree patterns
   $(\deg c_1, \deg c_2, \deg q, \deg s)$ that occur are exactly $(0,0,1,0)$, $(0,1,0,0)$, $(0,1,0,1)$ - the
   three cases of the proof and nothing else (in particular nothing with total degree $\ge 2$, although
   quadratic and cubic $c_i$ were on the grid).

2. **The same for type one.** For given $(n, c_2, s)$ every $(c_1, q, t)$ is obtained from $c_1 = \lambda d$,
   $t = m/\lambda$ with $d m = c_2 + s$, $d$ monic, and $c_2 s \mid n m + \lambda$. Same grid for $(c_2, s)$,
   685440 combinations; $t$ is not restricted in sign. Outcome: 3794 identities satisfy the hypotheses;
   **0 counterexamples**. Degree patterns $(\deg c_1, \deg c_2, \deg q, \deg s, \deg t)$: $(1,0,0,1,0)$,
   $(0,0,1,0,0)$, $(0,0,1,1,1)$, $(0,1,0,2,2)$ - the proof's cases (i), (ii) first and second sub-case, (iii).

3. **Degenerate cases by hand.**
   - All of $c_1, c_2, q, s$ constant: type two would need $n s + c_1 + c_2$ (degree 1, as $s \neq 0$) to be a
     constant, type one would need $n t + 1$ with $t \neq 0$ constant to be a constant. No such identity, so the
     claim is vacuous there; agrees with the proof ($\delta = 0$ excluded; relation (4)).
   - $t = 0$ in type one: impossible, $c_1 t = c_2 + s \neq 0$. $t$ negative somewhere although not assumed
     e.p.: excluded, the proof derives that $t$ is e.p. and treats $t(\kappa)$ in every case.
   - The equality case $5 c_1 q s = 1$ (a vanishing denominator in type two, $\deg c_2 = 1$, $\deg s = 0$):
     then $0 = n s + c_1$, impossible; the proof gets $5c_1qs - 1 > 0$ from the coefficient of $k$.
   - Boundary $n(\kappa) \downarrow 0$: all closed forms in the proof have the shape
     (positive) $\cdot\, \nu$ + (positive), so nothing degenerates at the boundary; very negative or very
     positive $\rho$ and small $W$ change nothing because everything is expressed through $\nu = n(\kappa)$.
   Outcome: no counterexample.

4. **Is the claim sharp, i.e. can the search see a failure at all?** Dropping "eventually positive" for a single
   polynomial breaks the conclusion for the others: $n = k$, $c_1 = c_2 = 1$, $q = (k-1)/5$, $s = -2$ satisfies
   $n s + c_1 + c_2 = -2k + 2 = 5 c_1 c_2 q s$, with $q$ e.p. but $q(1/2) < 0 < n(1/2)$. For type one,
   $n = k - 1$, $c_1 = -4/5$, $c_2 = 1/5$, $q = -5k/4$, $s = k/5 - 1$, $t = 1 - k/4$ satisfies both identities
   (checked by hand), $s$ is e.p., and $s(2) = -3/5 < 0 < n(2)$. The script finds 22575 (type two) and 2897
   (type one) such identities where a hypothesis fails and an e.p. polynomial is non-positive somewhere on
   $n > 0$. So the hypotheses are all needed, the statement is not vacuous, and the search does detect
   failures. Outcome: this does not touch the statement as written.

A bounded search proves nothing about all polynomials; it is only my failed attempt to refute. The verdict
rests on the line-by-line check below.

## The proof, step by step

**Facts (F1)-(F3).** (F1): $\operatorname{lc}(fg) = \operatorname{lc} f \operatorname{lc} g > 0$; for $f + g$
the leading coefficient is $\operatorname{lc}$ of the one of larger degree, or the sum of both if the degrees
agree - positive either way, degree $= \max$. (F2): $f = gh$, $f \ne 0$ gives $h \ne 0$ and
$\operatorname{lc} h = \operatorname{lc} f / \operatorname{lc} g > 0$. (F3): by definition. All correct.
$n$ is e.p. of degree 1 because $W > 0$. Correct.

### Type two

- (1) $e s = c_1 + c_2$ with $e = 5c_1c_2q - n$: rearrangement of the hypothesis. Correct. RHS e.p. of degree
  $\mu = \max(\deg c_1, \deg c_2)$ by (F1); so $e \ne 0$, and as $s \ne 0$, $\deg e + \deg s = \mu$. Correct.
  $\mu \le \delta$ since degrees are $\ge 0$. Correct.
- $\delta \ge 2$: $\deg(5c_1c_2q) = \delta > 1 = \deg n$, so $\deg e = \delta$. Then
  $\delta + \deg s = \mu \le \delta$ gives $\deg s = 0$, $\mu = \delta$; since
  $\delta = \mu + \min(\deg c_1, \deg c_2) + \deg q$ this gives $\min + \deg q = 0$. With $c_1$ constant (symmetry
  of the hypothesis in $c_1, c_2$ is real), $\deg c_2 = \delta$. The rewriting
  $n s = (5c_1qs - 1)c_2 - c_1$ is correct and $5c_1qs$ is a number. LHS has degree exactly 1; RHS has degree
  $\delta \ge 2$ or $0$. Contradiction. Correct.
- $\delta = 0$: $e = \text{const} - n$ has degree 1 ($W \ne 0$), $s \ne 0$, so $\deg(es) \ge 1$, but
  $c_1 + c_2$ is constant. Correct.
- Hence $\delta = 1$, one of $c_1, c_2, q$ has degree 1 and the others are positive constants (F3). Correct;
  the case $\deg c_1 = 1$ is the mirror image of $\deg c_2 = 1$ and the conclusion is symmetric.
- Case $\deg q = 1$: $es$ is a non-zero constant, so $e$, $s$ are non-zero constants; $s > 0$ by hypothesis and
  (F3); $e = (c_1 + c_2)/s > 0$; $q = (n + e)/(5c_1c_2)$ from the definition of $e$;
  $q(\kappa) = (\nu + e)/(5c_1c_2) > 0$. Correct, all four covered.
- Case $\deg c_2 = 1$, $\mu = 1$, $\deg e + \deg s = 1$.
  - $\deg s = 0$: $s > 0$ constant. $(5c_1qs - 1)c_2 = n s + c_1$ is the hypothesis rearranged. Coefficient of
    $k$: $(5c_1qs - 1)\operatorname{lc} c_2 = W s > 0$ and $\operatorname{lc} c_2 > 0$, so $5c_1qs - 1 > 0$.
    $c_2(\kappa) = (\nu s + c_1)/(5c_1qs - 1) > 0$. Correct.
  - $\deg s = 1$: $\deg e = 0$; $\operatorname{lc}(c_1 + c_2) = \operatorname{lc} c_2$ because
    $\deg c_2 = 1 > 0 = \deg c_1$; so $e \operatorname{lc} s = \operatorname{lc} c_2$, $e > 0$.
    $c_2 = (n + e)/(5c_1q)$, $c_2(\kappa) > 0$, $s(\kappa) = (c_1 + c_2(\kappa))/e > 0$. Correct.
  The two sub-cases exhaust $\deg e + \deg s = 1$. Correct.

### Type one

- $t$ e.p.: (F1) for $c_2 + s$, (F2) for $c_1 t = c_2 + s$. Correct; this is where the missing sign hypothesis
  on $t$ is recovered.
- (2): I recomputed: $c_1(nt + 1) = n(c_2 + s) + c_1 = 5c_1c_2qs$, so $(5c_1c_2q - n)s = nc_2 + c_1$. Correct.
- (3): I recomputed: $nt + 1 = 5c_2q(c_1t - c_2)$, so $(5c_1c_2q - n)t = 5c_2^2q + 1$. Correct.
- RHS of (3) e.p.: constant case gives a positive number plus 1; otherwise the leading coefficient is that of
  $5c_2^2q$, positive. Correct. Then (F2) with the e.p. factor $t$ gives $e$ e.p. (in particular $e \ne 0$).
  Correct.
- Degrees: $\deg c_1 + \deg t = \max(\deg c_2, \deg s)$ by (F1); $\deg(nt + 1) = 1 + \deg t$ as
  $\deg(nt) \ge 1$; so $1 + \deg t = \deg c_2 + \deg q + \deg s$. Substituting and using
  $\deg c_2 + \deg s = \max + \min$ gives (4). Correct.
- "We may assume $\deg c_2 \le \deg s$": both hypotheses and the conclusion are invariant under
  $c_2 \leftrightarrow s$. Note that $e$ is *not* invariant; after the swap $e$, (2), (3) and "$e$ is e.p." are
  to be read with the new $c_2$. They were derived from the symmetric hypotheses only, so they hold for either
  labelling. Fine (the proof could say this in one clause; not a gap).
- (4) with $\min = \deg c_2$: exactly one of $\deg c_1, \deg q, \deg c_2$ is 1. Correct.
- Case (i): RHS of (3) is the positive constant $5c_2^2q + 1$, so $e$, $t$ are non-zero constants, positive
  because both are e.p. $c_1 = (n + e)/(5c_2q)$; $c_1(\kappa) > 0$; (2) gives
  $s(\kappa) = (\nu c_2 + c_1(\kappa))/e > 0$. All five covered. Correct.
- Case (ii): RHS of (3) has degree 1, so $\deg e + \deg t = 1$.
  - $\deg t = 0$: $t > 0$ constant; $s = c_1 t - c_2$ constant and e.p. by hypothesis, so $s > 0$;
    $q = (nt + 1)/(5c_2s)$, $q(\kappa) = (\nu t + 1)/(5c_2 s) > 0$. Correct.
  - $\deg e = 0$: $e > 0$ (e.p.). $q = (n + e)/(5c_1c_2)$, $q(\kappa) > 0$;
    $t(\kappa) = (5c_2^2q(\kappa) + 1)/e > 0$; $s(\kappa) = (\nu c_2 + c_1)/e > 0$. Correct.
- Case (iii): $e = 5c_1q\,c_2 - n \ne 0$ has degree 0 or 1.
  - $\deg e = 0$: $e > 0$; $c_2 = (n + e)/(5c_1q)$, $c_2(\kappa) > 0$;
    $s(\kappa) = (\nu c_2(\kappa) + c_1)/e > 0$; $t(\kappa) = (c_2(\kappa) + s(\kappa))/c_1 > 0$. Correct.
  - $\deg e = 1$: a rational root $\kappa_0$ of $e$; (3) at $\kappa_0$ reads $0 = 5q\,c_2(\kappa_0)^2 + 1 \ge 1$
    with the positive constant $q$. Contradiction. Correct.

**Scope.** No bound is assumed anywhere: the degree arguments exclude all other degree patterns for arbitrary
polynomials, and positivity is shown for an arbitrary real $\kappa$ with $\nu = n(\kappa) > 0$, for arbitrary
rational $W > 0$ and $\rho$. The proof proves the statement as written. It uses only the hypotheses and
(F1)-(F3); it does not rely on `type-one` or `type-two`.

**Remarks (cosmetic, not gaps).** In case (iii) the sentence "$nc_2 + c_1$ has degree 2" and in case (ii) the
bound "$e$ has degree at most 1" are not used. The remark on the swap $c_2 \leftrightarrow s$ above.

## Verdict

pass - four attempts to refute (two exhaustive grid searches with exact positivity tests, the degenerate cases,
dropped hypotheses) found no counterexample, and every step of the proof is justified from the hypotheses and
(F1)-(F3).
