# Review of `residual-class` (The class 1 modulo 278460)

Referee report, written blind: I read the packet, the blueprint files of the statement and of the two
statements it uses (`layer-23`, `residual-23`), `lean/FiveOverN.lean` and `lean/FiveOverN/Solvable.lean`, and
ran my own script `notes/review/residual-class-20261121T150038Z-refute.py`. I did not read `notes/` (other
than my own two files), `journal/`, the git history or earlier reviews.

## Statement in my words

For every integer $n$ with $n \ge 2$ and $n \equiv 1 \pmod{278460}$ there exist positive integers $x, y, z$
(repetitions allowed) with $5xyz = n(yz + xz + xy)$, i.e. $5/n = 1/x + 1/y + 1/z$.

Quantifiers and hypotheses: one universal quantifier over $n$; two hypotheses ($n \ge 2$ and the congruence);
one existential conclusion. The members of the class are $n = 278460K + 1$ with $K \ge 1$
($K = 0$ gives $n = 1$, which the hypothesis $n \ge 2$ removes). $278460 = 2^2 \cdot 3^2 \cdot 5 \cdot 7
\cdot 13 \cdot 17$.

What kind of statement this is: it is the classical open residue class of the conjecture for $5/n$. It is
filed as a proposition, and its proof is a two-case reduction to `layer-23` (a proposition) and `residual-23`
(a conjecture, open). The statement has no `lean:` field, and the Lean project contains no theorem about the
modulus 278460 (I searched the sources for `278460`, `sorry`, `axiom`, `native_decide`: no hit), so there is
no Lean statement to read back. What is under review is the written reduction.

## Attempts to break it

1. **Search for a counterexample in the class (own script, part C).** For every $K = 1, \dots, 60000$, that
   is for all 60000 members $n = 278460K + 1 \le 16\,707\,600\,001$, I searched for a triple by a method that
   uses no identity on a residue class: for $a = 4, 9, 14, \dots$ put $x = (n + a)/5$, so
   $5/n - 1/x = a/(nx)$, and look for a divisor $d$ of $(nx)^2$ with $a \mid nx + d$ and
   $a \mid nx + (nx)^2/d$; then $y = (nx + d)/a$, $z = (nx + (nx)^2/d)/a$. Every triple found was checked in
   exact integer arithmetic against $5xyz = n(yz + xz + xy)$ with $x, y, z > 0$.
   Outcome: no counterexample. All 60000 members are solvable; the largest $a$ needed is $54$
   (at $n = 10\,394\,354\,881$). Among them are 10433 members with $n \bmod 23 \in \{1, 4, 6, 12\}$ (the part
   the proof hands to the conjecture), all solvable, e.g.
   $n = 3341521$: $(x, y, z) = (668305,\ 558288798081,\ 2975526319849611815595)$;
   $n = 6404581$ (the first member $\equiv 1 \pmod{23}$): $(1280917,\ 2050934199306,\ 144489116256379628646)$.
   This is a bounded search: it supports the statement on that range and proves nothing beyond it.

2. **Degenerate and smallest cases.** $n = 1$ lies in the residue class and is *not* solvable
   ($yz + xz + xy \le 3xyz < 5xyz$ for positive $x, y, z$; script part D confirms it on a box). So the
   hypothesis $n \ge 2$ is needed, and the statement has it; the proof carries $n \ge 2$ into both cases.
   The smallest member is $n = 278461 = 23 \cdot 12107$, a multiple of 23: it falls in case 1 with $k = 0$,
   which `layer-23` as stated does cover ($0 \notin \{1, 4, 6, 12\}$). Outcome: no break.

3. **Is the case split really exhaustive, and do the hypotheses really match? (script part B).** For
   $K = 1, \dots, 200000$ I evaluated the two hypothesis sets literally as the packet states them --
   layer-23: $n \ge 2$, $n \bmod 2730 = 1$, $n \bmod 23 \notin \{1,4,6,12\}$; residual-23: $n \ge 2$,
   $n \bmod 278460 = 1$, $n \bmod 23 \in \{1,4,6,12\}$ -- and asserted that exactly one holds. Outcome: exactly
   one holds every time (165219 times layer-23, 34781 times residual-23, ratio $\approx 4/23$ as expected);
   all 23 residues modulo 23 occur, as they must since $\gcd(278460, 23) = 1$
   ($278460 \equiv -1 \pmod{23}$). No member escapes both cases.

4. **Arithmetic quoted in the proof (script part A).** $278460 = 102 \cdot 2730$: true
   ($2730 \cdot 100 + 2730 \cdot 2 = 273000 + 5460$). Hence $2730 \mid 278460$. Outcome: correct.

5. **Circularity.** If `layer-23` or `residual-23` rested on `residual-class`, the reduction would be empty.
   I searched the blueprint for links: `residual-class` is linked only from `main`; `layer-23` links only to
   `divisor-pair` and `solvable`; `residual-23` links only to `solvable` and has no proof. Outcome: no cycle.

## The proof, step by step

- *"Let $n \ge 2$ be an integer with $n \equiv 1 \pmod{278460}$."* The hypotheses of the statement, nothing
  more. Fine.
- *"Since $278460 = 102 \cdot 2730$, the number $n - 1$ is divisible by 2730, that is $n \equiv 1
  \pmod{2730}$."* Why: $278460 \mid n - 1$ and $2730 \mid 278460$, so $2730 \mid n - 1$. The product is
  correct (attempt 4). Justified.
- *"Let $k$ be the residue of $n$ modulo 23."* $k \in \{0, \dots, 22\}$, and for $j \in \{0, \dots, 22\}$,
  $n \equiv j \pmod{23}$ iff $k = j$. Fine.
- *Case 1, $k \notin \{1, 4, 6, 12\}$.* Then $n \not\equiv 1, 4, 6, 12 \pmod{23}$ (by the equivalence just
  noted), and $n \ge 2$, $n \equiv 1 \pmod{2730}$ from above. `layer-23` as stated in the packet reads:
  "Every integer $n \ge 2$ with $n \equiv 1 \pmod{2730}$ and $n \not\equiv 1, 4, 6, 12 \pmod{23}$ is
  solvable." The three hypotheses are exactly the three facts in hand; in particular $k = 0$ is inside the
  statement (it excludes only the four residues). Used within its hypotheses. Justified.
- *Case 2, $k \in \{1, 4, 6, 12\}$.* Then $n \equiv 1, 4, 6$ or $12 \pmod{23}$, and $n \ge 2$,
  $n \equiv 1 \pmod{278460}$ are the original hypotheses. `residual-23` as stated reads: "Every integer
  $n \ge 2$ with $n \equiv 1 \pmod{278460}$ and $n \equiv 1, 4, 6$ or $12 \pmod{23}$ is solvable." The
  hypotheses match word for word. As a use of a listed statement within its hypotheses this step is
  justified. **It is, however, the whole mathematical content of the case:** `residual-23` is a conjecture
  with no proof. The step proves nothing by itself; it transfers the claim.
- *"One of the two cases holds."* $k \in \{1,4,6,12\}$ or not: a tautology; confirmed mechanically in
  attempt 3.

**Scope.** The proof covers every $n$ the statement quantifies over; it is not an enumeration and does not
restrict to a special case. What it establishes is exactly the implication

> (`layer-23` and `residual-23`) $\Longrightarrow$ `residual-class`,

and nothing more. The statement is therefore *not* proved unconditionally by this text: it holds once
`residual-23` holds, and `residual-23` is the same open problem cut down from 23 to 4 residues modulo 23 (it
still contains the class 1 modulo 6404580). The statement's own notes say so ("Until the conjecture is proved
this statement is not proved"), and the packet marks `residual-23` as "conjecture, open, not solid yet". By
the rules of this review the state of a dependency is tracked by `mh` and is not a ground for a verdict on
this proof; I record it here so that nobody reads a pass of this reduction as a proof of the class 1 modulo
278460. It is not one.

**Remarks that do not affect the verdict.**

- Calling the statement a proposition is defensible only because the dependency graph carries the
  condition. A reader who sees the statement alone should be told that it rests on a conjecture; the notes
  do that.
- The notes (Schinzel's Theorem 2, Stewart's fragments, the Pomerance-Weingartner bound, the counts for
  other moduli) are not part of the proof and I did not check them against the sources. One claim I did
  check by hand: for $n = 31 + 45t$, $x = 8 + 9t$, $y = nx(1+t)$, $z = n(1+t)$ one has
  $5/n - 1/x = 9/(nx)$ and $1/y + 1/z = (1 + x)/(nx(1+t)) = 9(1+t)/(nx(1+t)) = 9/(nx)$; correct, and
  $121 = 31 + 45 \cdot 2$ is in that class.
- The count in the notes "of the 22 classes ... coprime to 23, the layer covers 18 and the conjecture keeps
  4" is right ($22 - 4 = 18$).

## Verdict

pass - every step of the reduction is justified and uses `layer-23` and `residual-23` exactly as stated; I could not break the statement (no counterexample among the first 60000 members of the class, $n \le 16\,707\,600\,001$). The pass certifies the reduction only: the statement remains unproved until the open conjecture `residual-23` is proved.
