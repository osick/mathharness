# Referee report: `identity-types`

Scratch computation: `notes/review/identity-types-20261121T113427Z-check.py` (run as
`python3 notes/review/identity-types-20261121T113427Z-check.py`, about two minutes, pure Python with exact
rational arithmetic; its output is quoted below).

## Statement in my words

Fix rationals $W > 0$ and $\rho$ and the linear polynomial $n = Wk + \rho \in \mathbb{Q}[k]$. A polynomial is
"eventually positive" if it is non-zero with positive leading coefficient (positive constants included).

Claim: for **every** triple $x, y, z \in \mathbb{Q}[k]$ of eventually positive polynomials that satisfies the
polynomial identity $5xyz = n(yz + xz + xy)$, there is a permutation of $(x, y, z)$ after which at least one
of the following holds:

- (0) $x = \lambda_1 n$, $y = \lambda_2 n$, $z = \lambda_3 n$ with positive rationals $\lambda_i$,
  $\sum 1/\lambda_i = 5$;
- (I) there exist eventually positive $c_1, c_2, q, s, t \in \mathbb{Q}[k]$ with $c_1 t = c_2 + s$,
  $nt + 1 = 5 c_2 q s$, and $x = c_1 c_2 q$, $y = c_1 q s$, $z = n c_2 q s$;
- (II) there exist eventually positive $c_1, c_2, q, s \in \mathbb{Q}[k]$ with
  $ns + c_1 + c_2 = 5 c_1 c_2 q s$, and $x = c_1 c_2 q$, $y = n c_1 q s$, $z = n c_2 q s$.

Nothing is claimed about integrality of values, nor about uniqueness or exclusivity of the three cases. The
statement is purely about factorisation in $\mathbb{Q}[k]$. The two listed dependencies (`type-one`,
`type-two`) are used only to name the equations; I compared: the equations in (I) and (II) are literally those
of `type-one` and `type-two`, and the formulas for $x, y, z$ are the ones in the notes of those two lemmas.
No logical step of the proof rests on them.

## Attempts to break it

1. **Complete enumeration for given $x$ (does not use the proof's parametrisation).** For a fixed $x = a$
   every solution satisfies $(ey - na)(ez - na) = n^2a^2$ with $e = 5a - n$ (expand and use the identity), so
   $ey - na = \lambda d_0$ with $d_0$ a monic divisor of $n^2 a^2$ and $\lambda \in \mathbb{Q}^\times$; $\lambda$
   is forced by $e \mid na + \lambda d_0$ unless $e$ is constant (then I sampled 12 values of $\lambda$,
   positive and negative). I ran this for 10 choices of $n$ ($k$, $k+1$, $2k+1$, $3k+2$, $5k+4$, $5k+1$,
   $7k+3$, $\tfrac12 k - \tfrac13$, $60k+1$, $4k-3$) and 19481 polynomials $a$ = scalar times a product of at
   most three irreducible factors of known factorisation (linear factors including $n$ itself, $n+1$, $n+2$,
   $n+4$, $n-1$; the quadratics $k^2+1$, $k^2+k+1$; constants $a$ included; **no pruning** by any claim of the
   proof). For every identity found I ran my own decision procedure for "is of type (0)/(I)/(II) under some
   of the 6 renamings" (derived independently: with $G = \gcd(Y,Z)$, $Y = GY_1$, $Z = GZ_1$ one must have
   $c_1 = hY_1$ and the admissible $h$ have a least element), and every witness it returned was checked
   directly against the conditions written in the statement (eventual positivity of every parameter, the
   equations, the three product formulas).
   *Outcome:* 5134 distinct identities, every one of some type; 0 failures. No identity with $e$ not
   eventually positive and none with a constant denominator turned up, as the proof predicts.
   Degrees of $e$ that occurred: 0 (3816 times), 1 (1936), 2 (1906), 3 (72).

2. **Blind grid search.** For $n \in \{k,\ 2k+1,\ 5k+4,\ 3k-1\}$: all pairs $x \le y$ from about 460
   eventually positive polynomials of degree $\le 2$ with coefficients in
   $\{-2,-1,-\tfrac12,0,\tfrac15,\tfrac12,1,2,3\}$ (plus $n$, $\tfrac{n+1}5$, $\tfrac35 n$, $\tfrac12 n$,
   $2n$), $z := nxy/(5xy - n(x+y))$ kept when it is an eventually positive polynomial; 420447 pairs.
   *Outcome:* 87 further distinct identities, all of some type; 0 failures.

3. **Every claim of the proof on every identity found** (5226 distinct identities in all, including 5 made
   by hand). The script follows the proof literally and asserts each displayed claim: (1), $e$ eventually
   positive, (2), $\gcd(y',z') = 1$, (3), $\gcd(y'z', y'+z') = 1$, (4), $e \mid y'+z'$ and (5), (6),
   $n^2 \nmid y'z'$, the case split, $c_1c_2 \mid a$, $g = nqs$ resp. $g = qs$, (7), $\gcd(c_1,n) = 1$,
   $c_1 \mid c_2 + s$, and the final conditions of (I)/(II); in Step 1 each of the degree conclusions. In
   Step 2 it was run for **each** admissible choice of "$x$" (each denominator not divisible by $n$), since
   the proof says only "rename so that $n \nmid x$".
   *Outcome:* 0 failed assertions. Proof ended in case (0) 297 times, case (I) 5308 times (2654 identities,
   two choices of $x$ each), case (II) 2275 times. All three branches are exercised. (Observed, not claimed
   by the statement: the types were mutually exclusive in the sample, according to whether $n$ divides
   three, one or two of the denominators.)

4. **Degenerate cases by hand.**
   - Constant denominator $x = c$: then $e = 5c - n$ has leading coefficient $-W < 0$, while (1) forces $e$
     eventually positive; so no such identity exists. Consistent with the search (constants $a$ were tried).
   - $x = y = z$: forces $x = \tfrac35 n$, type (0) with $\lambda = (\tfrac35,\tfrac35,\tfrac35)$. Fine.
   - $n = 2k$, $(k, k, 2k)$: type (0), $\lambda = (\tfrac12,\tfrac12,1)$. Fine.
   - $e$ constant: $n = 5k+4$, $x = k+1$, $y = z = 2n(k+1)$. Here $y' = z' = 10$ is a constant; case (II)
     with $c_1 = c_2 = 10$, $q = (k+1)/100$, $s = 20$: $ns + c_1 + c_2 = 100k + 100 = 5c_1c_2qs$. Fine (the
     parameters are non-integer rationals, which the statement allows).
   - Is eventual positivity needed, and does the proof use it where it is needed? Yes:
     $x = n/5$, $y = nk$, $z = -nk$ satisfies the identity ($5xyz = -n^3k^2 = n(yz + xz + xy)$), $n$ divides
     all three, and the triple is not of the form (0). It is excluded only because $z$ is not eventually
     positive; the proof uses exactly this in Step 1 (via (F1): $y_1 + z_1 \neq 0$ of degree $\deg z_1$).
     So the hypothesis is essential and is used, not decorative.
   - $W$ non-integer, $\rho < 0$, $\rho = 0$: covered in attempt 1 ($\tfrac12 k - \tfrac13$, $4k - 3$, $k$).

   *Outcome:* no counterexample.

## The proof, step by step

Preliminaries. $\mathbb{Q}[k]$ is a PID; a degree-1 polynomial is irreducible, hence prime; Euclid's lemma.
(F1) product and sum of eventually positive polynomials are eventually positive and
$\deg(f+g) = \max$: correct, leading coefficients are positive so they add without cancelling. (F2) $f = gh$,
$f, g$ eventually positive $\Rightarrow$ $h \neq 0$ and $\operatorname{lc}(h) = \operatorname{lc}(f)/\operatorname{lc}(g) > 0$: correct. (F3) trivial.
$n$ is eventually positive because $W > 0$. The two steps are exhaustive ($n$ divides all three, or not).

**Step 1.** $x = nx_1$ etc.; $x_1, y_1, z_1$ eventually positive by (F2). Dividing by $n^3$:
$5x_1y_1z_1 = y_1z_1 + x_1z_1 + x_1y_1$; checked ($5n^3x_1y_1z_1 = n\cdot n^2(\dots)$). With
$d_1 \le d_2 \le d_3$ the right side has degree $\max(d_2+d_3, d_1+d_3, d_1+d_2) = d_2 + d_3$ by (F1) applied
twice, the left side $d_1+d_2+d_3$; so $d_1 = 0$ and $x_1 = \lambda_1 > 0$ by (F3). Substituting:
$(5\lambda_1 - 1)y_1z_1 = \lambda_1(y_1 + z_1)$; checked. Right side is non-zero of degree $d_3$ by (F1), so
$5\lambda_1 - 1 \ne 0$, left side has degree $d_2 + d_3$, so $d_2 = 0$, $y_1 = \lambda_2 > 0$. Then
$(5\lambda_1\lambda_2 - \lambda_1 - \lambda_2) z_1 = \lambda_1\lambda_2$; checked
($(5\lambda_1 - 1)\lambda_2 z_1 - \lambda_1 z_1 = \lambda_1\lambda_2$). Right side is a non-zero constant, so
the scalar on the left is non-zero and $z_1$ is a constant, positive by (F3). Dividing by
$\lambda_1\lambda_2\lambda_3 \neq 0$ gives $\sum 1/\lambda_i = 5$. The renaming by degree is harmless since
(0) is symmetric. Correct.

**Step 2.** Rename so $n \nmid x$; $a = x$, $e = 5a - n$.

- (1) $e\,yz = na(y+z)$: from $5ayz - nyz = n(ay + az)$. Correct.
- $e$ eventually positive: right side of (1) is eventually positive by (F1), $yz$ is, so (F2) gives it; in
  particular $e \ne 0$. Correct.
- (2): $n \mid e \Rightarrow n \mid 5a \Rightarrow n \mid a$ (5 is a unit), contradiction; $n$ irreducible so
  $\gcd(e,n) = 1$. $\gcd(5a - n, a) = \gcd(n, a) = 1$ as $n$ is irreducible and $n \nmid a$. Coprime to both
  factors, hence to the product. Correct.
- $g$ = monic gcd of $y, z$ (exists, both non-zero), $y = gy'$, $z = gz'$, $\gcd(y', z') = 1$; $g$ is monic
  hence eventually positive, so $y', z'$ are by (F2). (3): (1) reads $e g^2 y'z' = na\,g(y'+z')$, cancel $g$.
  Correct.
- $\gcd(y'z', y'+z') = 1$: an irreducible common divisor is prime, divides $y'$ or $z'$, and the sum, hence
  both. Correct. So from (3) $y'z' \mid na(y'+z')$ gives (4) $y'z' \mid na$. Correct.
- From (3) and (2): $e \mid y'+z'$. $s := (y'+z')/e$ is eventually positive by (F1), (F2) since $e$ is. (5),
  and (6) by cancelling $e \neq 0$. Correct.
- "$n$ divides at most one of $y', z'$": immediate from coprimality ($n$ is not a unit). The preceding
  sentence about $n^2 \nmid na$ is true but not needed. No harm.
- **Case II** ($n \nmid y'$, $n \nmid z'$): $n$ prime, so $\gcd(y'z', n) = 1$, and (4) gives $y'z' \mid a$.
  $c_1 = y'$, $c_2 = z'$ (eventually positive, shown above), $q = a/(c_1c_2)$ eventually positive by (F1),
  (F2). (6): $g c_1c_2 = n c_1c_2 q s \Rightarrow g = nqs$; $y = n c_1 q s$, $z = n c_2 q s$, $x = c_1c_2q$.
  (5): $(5c_1c_2q - n)s = c_1 + c_2$, i.e. the type-two equation. All four parameters eventually positive.
  This is (II) exactly as stated. Correct.
- **Case I** ($n \mid z'$ after swapping $y, z$; then $n \nmid y'$ by coprimality): $c_1 = y'$,
  $c_2 = z'/n$ eventually positive by (F2). (4): $c_1 n c_2 \mid na \Rightarrow c_1c_2 \mid a$; $q$ eventually
  positive. (6): $g c_1 n c_2 = n c_1c_2qs \Rightarrow g = qs$; $y = c_1qs$, $z = n c_2 q s$. (5):
  $(5c_1c_2q - n)s = c_1 + nc_2 \iff c_1(5c_2qs - 1) = n(c_2 + s)$, which is (7); checked.
  $\gcd(c_1, n) = 1$ since $n$ is irreducible and $n \nmid y'$; so $c_1 \mid c_2 + s$, $t$ is a polynomial,
  eventually positive by (F1), (F2). Cancelling $c_1 \neq 0$ in (7): $nt + 1 = 5c_2qs$. All five parameters
  eventually positive. This is (I) exactly as stated. Correct.

Scope: the argument is a general algebraic proof for all $W > 0$, $\rho$ and all admissible triples; no
enumeration or bound enters. It proves the statement as written (existence of the parameters in
$\mathbb{Q}[k]$, after a renaming), and nothing in the statement goes beyond what is derived. The
dependencies `type-one` and `type-two` are not used as inferences, only cited for the names of the
equations, which agree with them.

Minor remarks (not gaps):

- The sentence "Since $n$ is irreducible and $n \nmid a$, the polynomial $n^2$ does not divide $na$, hence by
  (4) not $y'z'$" is superfluous.
- In Step 1, the non-vanishing of $5\lambda_1\lambda_2 - \lambda_1 - \lambda_2$ is used implicitly (it follows
  from the right side being non-zero); it could be said in three words.
- `type-one` allows $t \ge 0$ while here $t$ is eventually positive; no conflict, just a remark.

## Verdict

pass
