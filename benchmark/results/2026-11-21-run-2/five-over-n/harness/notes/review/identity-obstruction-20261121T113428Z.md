# Referee report: `identity-obstruction` (No polynomial identity covers a residue class that contains 1)

Referee, blind: I read the packet, the blueprint files of the statements it uses (`solvable`,
`identity-types`, `identity-positivity`) and nothing in `notes/` (other than my own two files),
`journal/`, the git history or earlier reviews. My scratch computation is
`notes/review/identity-obstruction-20261121T113428Z-check.py`.

## Statement in my words

Fixed data: integers $W \ge 1$ and $\rho$; the linear polynomial $n = Wk + \rho \in \mathbb{Q}[k]$.

Definition. A *polynomial identity for the class of $\rho$ mod $W$* is a triple $x, y, z \in \mathbb{Q}[k]$
such that (i) there is a $K$ with $x(k), y(k), z(k) \in \mathbb{Z}_{>0}$ for all integers $k \ge K$, and
(ii) $5xyz = n(yz + xz + xy)$ as polynomials.

- **(a)** For every such triple and *every* integer $k$ (of either sign, no lower bound $K$) with
  $Wk + \rho \ge 1$, the three values $x(k), y(k), z(k)$ are positive integers. Consequently every integer
  $m \ge 1$ with $m \equiv \rho \pmod W$ is solvable: there are positive integers $X, Y, Z$ with
  $5XYZ = m(YZ + XZ + XY)$.
- **(b)** If such a triple exists, then $W \nmid \rho - 1$. (For $W = 1$ this says: there is no polynomial
  identity at all.)
- **(c)** For every integer $M \ge 1$ and every finite (possibly empty) list of classes $\rho_i$ mod $W_i$,
  each of which has a polynomial identity, with $N = \operatorname{lcm}(M, W_1, \dots, W_r)$: no integer
  $m \equiv 1 \pmod N$ lies in any class $\rho_i$ mod $W_i$. Hence, for every $M$ and every such finite list,
  arbitrarily large integers $\equiv 1 \pmod M$ lie in none of the classes.

Scope as written: one variable $k$, $n$ of degree exactly $1$ with integer coefficients, rational
coefficients for $x, y, z$, finitely many classes. Nothing is claimed about identities in several
variables or along $n(k)$ of higher degree.

## Attempts to break it

1. **Degenerate and boundary cases by hand.** Outcome: no counterexample.
   - $W = 1$: (b) asserts there is no identity at all. Checked independently of the proof: comparing degrees
     in (ii) (positive leading coefficients cannot cancel in $yz + xz + xy$) the member of least degree has
     degree exactly $1$; being integer-valued it is $\alpha k + \beta$ with integers $\alpha, \beta$, and the
     leading coefficients force $W/5 \le \alpha \le 3W/5$ for the linear member with the smallest $\alpha$.
     For $W = 1$ (and $W = 2$ unless $\alpha = 1$) no such integer exists. Consistent.
   - Is the hypothesis $n(k) \ge 1$ in (a) needed, or is the claim perhaps true by accident only because it is
     weak? It is sharp: $n = 5k + 4$, $x = k + 1$, $y = z = 2n(k + 1)$ is an identity, and at $k = -1$
     ($n = -1$) $x = 0$. So (a) cannot be extended to $n(k) \le 0$, and it does not claim that.
   - Other representative of the class ($\rho + jW$): substitute $k \mapsto k - j$; nothing changes.
     $r = 0$ in (c): $N = M$, vacuous. $m = 1$ in (a): allowed ($m \ge 1$), and it is exactly what (b) uses.
   - $n = 1$ with signs allowed: $5XYZ = YZ + XZ + XY$ has no solution in non-zero integers at all
     ($|1/X + 1/Y + 1/Z| \le 3$); so an identity for a class containing $1$ would need two of $x, y, z$ to
     vanish at the $k$ with $n(k) = 1$. This is what a counterexample to (b) would have to look like.

2. **Constructing a sign change where $n > 0$ (the only way (a) can fail).** Outcome: impossible, and the
   attempt turned into an independent proof of the positivity in (a) that uses neither of the two lemmas.
   If $x(\kappa) = 0$ with $n(\kappa) > 0$, (ii) at $\kappa$ gives $0 = n(\kappa) y(\kappa) z(\kappa)$, so a
   second member vanishes at $\kappa$ and the poles of $1/x, 1/y, 1/z$ at $\kappa$ would have to cancel, which
   needs a member that is negative just to the right of $\kappa$, hence a larger real root. Take instead the
   *largest* real zero $\kappa^*$ of $xyz$ in the half line $n > 0$. To the right of $\kappa^*$ the three
   polynomials have no zero and are positive for large arguments, so they are positive on
   $(\kappa^*, \infty)$, and there $1/x + 1/y + 1/z = 5/n$. As $\kappa \to \kappa^* +$ the right-hand side
   tends to the finite number $5/n(\kappa^*)$, while the left-hand side is a sum of positive terms one of
   which tends to $+\infty$. Contradiction; so $x, y, z$ have no real zero where $n > 0$ and are positive
   there. Together with the integrality preliminary this gives (a), hence (b) and (c). So the statement is
   true by a second route.

3. **Enumeration of identities without the type-one / type-two classification** (script, Part A). For linear
   $x = \alpha k + \beta$ put $A/B = 5/n - 1/x$ in lowest terms in $\mathbb{Q}[k]$; all polynomial solutions
   of $1/y + 1/z = A/B$ are $y = (u + v)B/(Av)$, $z = (u + v)B/(Au)$ with coprime $u, v$, $uv \mid B$,
   $A \mid u + v$. Range: $W \le 22$, all $\rho \in [0, W)$, $\alpha$ the integers in $[W/5, 3W/5]$ and
   $Wj/10$ for $j = 2..6$, $|\beta| \le 15$, free constant $c = \pm p/q$ with $p, q \le 6$ when $A$ is
   constant. Outcome (`python3 notes/review/identity-obstruction-20261121T113428Z-check.py 22 15 6 480`):

       candidates tried:                          2149098
       eventually positive polynomial identities: 871015
       ... with a real root where n > 0:          0        (exact, Sturm)
       integer-valued identities:                 3594
       ... for a class with rho = 1 mod W:        0
       ... not positive integers at some k with n(k) >= 1: 0  (range capped for 0)
       W =  5: classes with an integer-valued identity: [0, 2, 3, 4]
       W =  9: classes with an integer-valued identity: [0, 3, 4, 6, 7, 8]
       W = 10: classes with an integer-valued identity: [0, 2, 3, 4, 5, 6, 7, 8, 9]
       W = 12: classes with an integer-valued identity: [0, 2, 3, 4, 6, 7, 8, 9, 10, 11]
       moduli W whose class of 1 has an identity: []

   The test is not vacuous (it finds the known identities, e.g. $n = 5k + 3$: $x = k + 1$,
   $y = z = n(k + 1)$), every class of $1$ is missing, and each integer-valued identity was evaluated at
   every integer $k$ from the first with $n(k) \ge 1$ up to a Cauchy bound for the real roots. This is a
   bounded search and proves nothing beyond its range; it failed to refute.

4. **Blind numeric test for the class of $1$** (script, Part C), with no polynomial algebra: for
   $n = Wk + 1$, $2 \le W \le 40$, integer $\alpha \in [W/5, 3W/5]$, $|\beta| \le 20$ (13776 candidates),
   is $5/n(k) - 1/(\alpha k + \beta)$ a sum of two unit fractions for every $k$ in $40..400$? A polynomial
   identity for a class containing $1$ would give a candidate that never fails. Outcome: no candidate
   survives the window; the longest run before the first failure is 122 values of $k$
   ($W = 10$, $x = 2k + 2$, fails at $k = 162$).

5. **$n = 1$ by brute force** (script, Part 0): no positive solution of $5XYZ = YZ + XZ + XY$ with
   $X \le Y \le Z \le 120$, and none in non-zero integers in $[-40, 40]^3$. Agrees with the inequality in (b).

## The proof, step by step

**Preliminary 1** (positive at all large integers $\Rightarrow$ non-zero with positive leading coefficient).
Why: the zero polynomial is not positive anywhere; a negative leading coefficient makes the polynomial
negative at all large arguments. Correct.

**Preliminary 2** ($f \in \mathbb{Q}[k]$ integer at all integers $k \ge K$ $\Rightarrow$ integer at all
integers). Induction on $\deg f$, for all $K$ at once. Constant: $f = f(K) \in \mathbb{Z}$. Step:
$\Delta f = f(k + 1) - f(k)$ has smaller degree and is integer at all $k \ge K$ (both $k$ and $k + 1$ are
$\ge K$), so by induction at all integers; for $k < K$, telescoping gives
$\sum_{j = k}^{K - 1} \Delta f(j) = f(K) - f(k)$, so $f(k) = f(K) - \sum \Delta f(j) \in \mathbb{Z}$. I checked
the telescoping sum and the range of $j$. Correct. ("or zero" for $\Delta f$ cannot occur when
$\deg f \ge 1$; harmless.)

**(a), set-up.** By (i) and the preliminaries, $x, y, z$ are eventually positive and integer-valued on
$\mathbb{Z}$. Correct. $k_1$ an integer with $\nu = n(k_1) \ge 1$; $\nu$ is an integer because $W, \rho, k_1$
are.

**(a), use of `identity-types`.** Its hypotheses, as stated: $W > 0$ and $\rho$ rational (here integers,
$W \ge 1$); $x, y, z \in \mathbb{Q}[k]$ eventually positive; $5xyz = n(yz + xz + xy)$. All hold. Its
conclusion is "after renaming, one of (0), (I), (II)"; the claim to be proved (all three values at $k_1$
positive) is symmetric in $x, y, z$, so the renaming is harmless. Used within its hypotheses.

- Case (0): $x = \lambda_1 n$ etc. with $\lambda_i > 0$; at $k_1$: $\lambda_i \nu > 0$. Correct.
- Case (I): `identity-types` supplies eventually positive $c_1, c_2, q, s, t$ with $c_1 t = c_2 + s$,
  $nt + 1 = 5 c_2 q s$, $x = c_1 c_2 q$, $y = c_1 q s$, $z = n c_2 q s$. `identity-positivity`, type one,
  needs: $c_1, c_2, q, s$ eventually positive, $t \in \mathbb{Q}[k]$, the same two equations, the same
  $W, \rho, n$ - exactly what is supplied - and gives positivity at every real $\kappa$ with
  $n(\kappa) > 0$; $\kappa = k_1$ qualifies since $\nu \ge 1 > 0$. Then $x(k_1) = c_1 c_2 q > 0$,
  $y(k_1) = c_1 q s > 0$, $z(k_1) = \nu c_2 q s > 0$. Correct.
- Case (II): supplied: eventually positive $c_1, c_2, q, s$ with $ns + c_1 + c_2 = 5 c_1 c_2 q s$ and
  $x = c_1 c_2 q$, $y = n c_1 q s$, $z = n c_2 q s$; this is the hypothesis of `identity-positivity`, type
  two, verbatim; positivity at $k_1$ follows as in case (I). Correct.

**(a), conclusion.** $x(k_1), y(k_1), z(k_1)$ are positive (cases) and integers (Preliminary 2); a polynomial
identity may be evaluated at $k_1$, giving $5XYZ = \nu(YZ + XZ + XY)$, which is the definition `solvable`
for the non-negative integer $\nu$. For $m \ge 1$, $m \equiv \rho \pmod W$: $k_1 = (m - \rho)/W$ is an
integer and $n(k_1) = m \ge 1$. Correct, and it covers every $m \ge 1$ of the class, as claimed.

**(b).** $\rho \equiv 1 \pmod W$ makes $m = 1$ a member of the class with $m \ge 1$, so (a) applies and $1$
is solvable: positive integers with $5XYZ = YZ + XZ + XY$. From $X, Y, Z \ge 1$: each of $YZ, XZ, XY$ is
$\le XYZ$, so the right-hand side is $\le 3XYZ < 5XYZ$ (as $XYZ > 0$). Contradiction. Correct.

**(c).** $W_i \mid N$, so $m \equiv 1 \pmod N$ gives $m \equiv 1 \pmod{W_i}$; with
$m \equiv \rho_i \pmod{W_i}$ this is $\rho_i \equiv 1 \pmod{W_i}$, contradicting (b) for the given identity.
Last sentence: $M \mid N$, so the integers $1 + jN$ ($j \to \infty$) are $\equiv 1 \pmod M$, arbitrarily
large, and in none of the classes; so "every sufficiently large $n \equiv 1 \pmod M$ is in one of the
classes" fails. Correct. (Here "$n$" is an integer although $n$ is a polynomial elsewhere: a clash of
letters, not a gap.)

**Scope.** The proof proves (a), (b), (c) as written, for all $W \ge 1$, all $\rho$, all identities in the
sense of the definition; no bounded search enters the proof. It uses only the hypotheses, the two
preliminaries proved in place, and the three listed statements within their hypotheses.

**Remarks (not gaps).**
- `identity-types` and `identity-positivity` are listed as "claimed, not solid yet"; this report passes the
  present proof relative to their statements as listed and does not referee them. For what it is worth, the
  argument in attempt 2 gives the positivity in (a) directly, without either lemma (and it gives the
  conclusion of `identity-positivity` as well: $x, y, z$ built from the parameters are positive where
  $n > 0$, so no parameter vanishes there). So the truth of this theorem does not hinge on them.
- The "Notes" of the blueprint file (what the theorem says about this project's Lean theorems, the open
  conjecture, the comparison with $4/n$) are commentary; they are not part of the statement and I did not
  referee them. In particular whether every `mod_M_r` proof in `lean/` is literally a finite list of
  identities in the sense of this definition is a separate claim.

## Verdict

pass
