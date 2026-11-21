# Referee report: `identity-obstruction` - No polynomial identity covers a residue class that contains 1

Referee, blind. Written from `mh packet identity-obstruction` only. I did not open the earlier reports on this
statement that lie in `notes/review/`, nor `journal/`, nor the git history. When I compared the packet with
`blueprint/identity-obstruction.md` I saw its `## Notes` section (remarks on the project and on the history of
the proof); it is not part of the statement or the proof and I gave it no weight. The statement has no `lean:`
key, so there is no Lean statement to read back: it is a theorem in words only.

Scratch files (mine): `notes/review/identity-obstruction-20261121T125308Z-search.py` and
`notes/review/identity-obstruction-20261121T125308Z-control.py`.

## Statement in my words

Fix integers $W \ge 1$ and $\rho$ and put $n = Wk + \rho$. A *polynomial identity for the class of $\rho$
modulo $W$* is a triple $x, y, z \in \mathbb{Q}[k]$ such that

- (i) there is a $K$ with $x(k), y(k), z(k) \in \mathbb{Z}_{>0}$ for **all** integers $k \ge K$, and
- (ii) $5xyz = n(yz + xz + xy)$ holds as an equation of polynomials.

Claims, with all quantifiers:

- **(a)** For all $W \ge 1$, all $\rho$, every such triple and every integer $k$ with $Wk + \rho \ge 1$ (not
  only $k \ge K$): $x(k), y(k), z(k)$ are positive integers. Consequently every integer $m \ge 1$ with
  $m \equiv \rho \pmod W$ is solvable (there are positive integers $X, Y, Z$ with $5XYZ = m(YZ + XZ + XY)$).
- **(b)** For all $W \ge 1$ and $\rho$: if a polynomial identity for the class of $\rho$ modulo $W$ exists, then
  $W \nmid \rho - 1$. (For $W = 1$ this says that there is no identity at all.)
- **(c)** For all $M \ge 1$ and every finite family ($r \ge 0$) of pairs $(W_i, \rho_i)$ each of which has a
  polynomial identity, with $N = \operatorname{lcm}(M, W_1, \dots, W_r)$: no integer $m \equiv 1 \pmod N$
  satisfies $m \equiv \rho_i \pmod{W_i}$ for any $i$. Consequence: there are no $M$, finite family and bound
  $B$ such that every $m \ge B$ with $m \equiv 1 \pmod M$ lies in one of the classes.

Not claimed: anything about arguments that are not finite lists of one-variable polynomial identities, and
anything about classes that do not contain $1$.

The only dependency is the definition `solvable`, used as stated (for $m \ge 1$, positive integers
$X, Y, Z$ with $5XYZ = m(YZ + XZ + XY)$).

## Attempts to break it

1. **Degenerate cases by hand.**
   - $W = 1$: every $\rho$ is $1$ modulo $1$, so (b) says no identity exists. Indeed (a) would make $1$
     solvable, and $5 = 1/X + 1/Y + 1/Z \le 3$ is impossible. No contradiction with the statement.
   - $r = 0$ in (c): no classes, the claim is empty and true; $N = M$.
   - Constant denominators: impossible in an identity ($1/x < 5/n \to 0$), so Step 1's "leading coefficient"
     never meets a degenerate case that matters; a positive constant would be handled correctly anyway.
   - Equality case of Step 2, $n(\kappa^*) = 0$: occurs, e.g. $n = 2k$, $x = y = k$, $z = 2k$
     ($5/(2k) = 1/k + 1/k + 1/(2k)$), largest root $\kappa^* = 0$ with $n(0) = 0$. The proof only claims
     $n(\kappa^*) \le 0$, and (a) only speaks of $n(k) \ge 1$: consistent ($k = 1$: $5/2 = 1 + 1 + 1/2$).
   - Strict case: $n = 5k + 4$, $x = k + 1$, $y = z = 2(k+1)(5k+4)$; roots $-1$ and $-4/5$, both with
     $n \le 0$; at $k = 0$: $5/4 = 1 + 1/8 + 1/8$. Consistent.
   - Negative $\rho$ or $\rho \ge W$: nothing in the proof uses $0 \le \rho < W$.

   Outcome: no counterexample.

2. **Exhaustive enumeration of identities in a box, testing (a) and (b)** (`...-search.py integral`).
   For large $k$ the three unit fractions are positive and add up to $5/n \sim 5/(Wk)$, so the asymptotically
   smallest denominator, say $x$, is linear, $x = ak + b$ with integers $a, b$ and $W/5 \le a \le 3W/5$. With
   $p = 5x - n$, $q = nx$ one has $(py - q)(pz - q) = q^2$, so $py - q = cD$ with $D$ a monic divisor of
   $(nx)^2$ and $c \in \mathbb{Q}$; $c$ is forced when $p$ is not constant and $D$ does not vanish at the root
   of $p$, and otherwise I tried all $c = \pm u/v$ with $u, v$ up to a bound. Every solution is rebuilt as
   exact polynomials over $\mathbb{Q}$, the identity is re-verified, integrality is decided exactly (values at
   $\deg + 1$ consecutive integers), and then (a) is tested at **every** integer $k$ from the least one with
   $n(k) \ge 1$ up to beyond the Cauchy root bound.
   - $W \le 24$, all $\rho$ modulo $W$, $|b| \le 20$, free $c$ with $u, v \le 6$: 1702 polynomial identities,
     0 violations of (a), 0 identities for a class containing 1.
   - $W \le 12$, $|b| \le 45$, $u, v \le 10$: 575 identities, 0 violations, 0 for a class containing 1.
   - The search is not blind to identities: for $W \le 10$ it finds exactly the classes one expects, e.g.
     $0 \bmod 2$, $0 \bmod 3$, $3 \bmod 4$, $0, 2, 3, 4 \bmod 5$, $0 \bmod 7$, $4, 7 \bmod 9$ - and never
     $1 \bmod W$.

   Outcome: no counterexample. (A bounded search; it supports, it does not prove.)

3. **The class of 1 alone, wider moduli** (`...-search.py integral 110 25 6 only1`): $W \le 110$,
   $\rho \equiv 1$, $|b| \le 25$: 0 identities. Outcome: no counterexample to (b).

4. **Attack on Step 2 without integrality** (`...-search.py algebraic 10 10 4`). Step 2 uses only that
   $x, y, z$ are positive for large $k$ and that $n$ is increasing, so it should hold for all rational
   solutions. For $W \le 10$, $|b| \le 10$: 21189 triples $x, y, z \in \mathbb{Q}[k]$ with positive leading
   coefficients satisfying the identity; for each an exact Sturm count of the real roots of $xyz$ in
   $(-\rho/W, \infty)$: always 0. Negative control (`...-control.py`, part 2): when the positivity at infinity
   is dropped, 13254 of 14956 solutions do have a root where $n > 0$, so the test can fail and the hypothesis
   is really used. Outcome: Step 2 survives; it is not vacuous.

5. **Is the hypothesis "all sufficiently large $k$" needed, and does weakening it break (b)?** Yes and yes:
   $W = 5$, $\rho = 1$, $x = k + 1$, $y = z = (5k+1)(k+1)/2$ satisfies the identity and is positive, but is an
   integer only for odd $k$. With $k = 2j + 1$ it becomes a genuine identity for the class of $6$ modulo $10$,
   which does not contain $1$. So this is not a counterexample; it shows the statement is sharp in its
   definition. The control script (part 3) finds 440 such rational solutions for the class of $1$ with
   $W \le 10$; each is positive at $k = 0$ (as Step 2 predicts) and each has a non-integer value there (as
   (b) needs).

6. **Against the Lean results of the project.** If some theorem `mod_M_1` existed that is proved by a finite
   list of identities, (c) would be in trouble. The 67 theorems `mod_M_r` in `lean/FiveOverN/` have no
   $r = 1$ and no $M = 1$ among them. Brute force (control, part 4): among $1 \le n \le 60$ only $n = 1$ is
   not solvable. Outcome: consistent.

## The proof, step by step

**(a), Step 1** (each of $x, y, z$ is positive at all large reals). Each is non-zero because it takes positive
values; its leading coefficient cannot be negative, since then it would be negative at all large integers,
against (i). A non-zero polynomial with positive leading coefficient is eventually positive on the reals.
Correct; covers positive constants too.

**(a), Step 2** (positivity wherever $n > 0$, for real arguments).
- $xyz \ne 0$: product of non-zero polynomials. Correct.
- No real root of $xyz$: each factor has constant sign on $\mathbb{R}$ (intermediate value theorem), positive
  by Step 1. Correct.
- Otherwise $\kappa^*$ = largest real root of $xyz$; it exists (finitely many roots, at least one). On
  $(\kappa^*, \infty)$ no factor vanishes, so each has constant sign there, positive by Step 1: this is (1).
  Correct.
- Claim $n(\kappa^*) \le 0$. Assume $n(\kappa^*) > 0$; pick $f \in \{x, y, z\}$ with $f(\kappa^*) = 0$ (exists
  since $xyz(\kappa^*) = 0$), the others $g, h$. For real $\kappa > \kappa^*$: $n(\kappa) > n(\kappa^*) > 0$
  because $W > 0$; the polynomial identity (ii) may be evaluated at any real number; $n x y z$ is positive at
  $\kappa$ by (1), so division gives $5/n(\kappa) = 1/f + 1/g + 1/h > 1/f(\kappa)$ as $g, h > 0$. With
  $f(\kappa) > 0$ and $n(\kappa) > 0$ this is $f(\kappa) > n(\kappa)/5 > n(\kappa^*)/5$. Letting
  $\kappa \downarrow \kappa^*$, continuity gives $f(\kappa^*) \ge n(\kappa^*)/5 > 0$ (strict becomes weak in
  the limit, the right side is a fixed positive number), contradicting $f(\kappa^*) = 0$. I checked each
  inequality; correct. I looked for the one way this could fail - a cancellation of poles such as
  $1/f + 1/g$ staying bounded near a common zero - and it is excluded exactly because both terms are positive
  to the right of the largest root.
- Final line: $n(\kappa) > 0 \ge n(\kappa^*)$ and $n$ increasing give $\kappa > \kappa^*$, then (1). Correct.

**(a), Step 3** (integer values at all integers). Lemma: $f \in \mathbb{Q}[k]$ with $f(k) \in \mathbb{Z}$ for
all integers $k \ge K$ is integer valued on $\mathbb{Z}$. Induction on the degree, for the given $K$:
constants equal $f(K)$; for $\deg f \ge 1$ the difference $\Delta f$ has smaller degree and integer values for
$k \ge K$, hence everywhere, and the telescoping sum $\sum_{j=k}^{K-1} \Delta f(j) = f(K) - f(k)$ gives
$f(k) \in \mathbb{Z}$ for $k < K$. Correct (I checked the sum's limits). The hypothesis is supplied by (i).

**(a), Conclusion.** For an integer $k_1$ with $n(k_1) \ge 1$: positive by Step 2 at $\kappa = k_1$, integers
by Step 3; (ii) evaluated at $k_1$ is the defining equation of `solvable` for $\nu = n(k_1) \ge 1$. An integer
$m \ge 1$, $m \equiv \rho \pmod W$, is $n(k_1)$ with $k_1 = (m - \rho)/W \in \mathbb{Z}$. Correct, and this is
the statement for every such $k$, not only for large ones.

**(b).** If $\rho \equiv 1 \pmod W$, then $m = 1$ is $\ge 1$ and in the class, so by (a) there are positive
integers with $5XYZ = YZ + XZ + XY \le 3XYZ < 5XYZ$ (using $X, Y, Z \ge 1$ and $XYZ > 0$). Contradiction.
Correct.

**(c).** $m \equiv 1 \pmod N$ and $W_i \mid N$ give $m \equiv 1 \pmod{W_i}$; with $m \equiv \rho_i \pmod{W_i}$
this is $\rho_i \equiv 1 \pmod{W_i}$, against (b). For the last sentence: $M \mid N$, the numbers $1 + tN$
($t \to \infty$) are arbitrarily large, are $1$ modulo $M$, and lie in none of the classes. Correct, also for
$r = 0$.

**Scope.** The proof contains no search or enumeration; it proves (a), (b), (c) for all $W$, $\rho$, $M$ and
all finite families, as written. It uses only the hypotheses and the definition `solvable`. My computations
above are attempts at refutation, not part of the proof.

**Remarks, not gaps.**
- The induction in Step 3 is to be read with the same $K$ throughout (or for all $K$ at once); either reading
  works.
- (c) is a statement about coverage by classes that have one-variable polynomial identities, nothing more.
  Whether every theorem `mod_M_r` of the project is such a finite list is said only in the Notes; it is not
  part of this statement and I did not referee it.

## Verdict

pass - every step of (a), (b), (c) is justified from the hypotheses and the definition of solvable, and six different attempts to break the statement (degenerate cases, two exhaustive enumerations of identities, an exact root count against Step 2 with a negative control, a weakened-hypothesis control, the project's Lean results) found no counterexample.
