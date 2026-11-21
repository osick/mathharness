# Referee report: The class 1 modulo 278460 (`residual-class`)

## Statement in my words

For every integer $n$ with $n \ge 2$ and $n \equiv 1 \pmod{278460}$ (so in fact $n \ge 278461$) there exist
positive integers $x, y, z$, not necessarily distinct, with $5xyz = n(yz + xz + xy)$; equivalently
$5/n = 1/x + 1/y + 1/z$. One universal quantifier (over $n$), two hypotheses ($n \ge 2$, the congruence), one
existential conclusion. There is no Lean statement attached to this statement (no `lean:` entry, and no
theorem on the modulus 278460 alone in `lean/`), so there is nothing in Lean to read back.

Read without its dependencies this is the open conjecture on $5/n$ restricted to the one class that no
identity reaches. What is under review is therefore a reduction: the statement follows from the proposition
on the class 1 modulo 2730 outside the residues 1, 4, 6, 12 modulo 23 (`layer-23`, verified) and from the
proposition on the class 1 modulo 278460 with residue 1, 4, 6 or 12 modulo 23 (`residual-23`, claimed, not
solid).

## Attempts to break it

Scratch: `notes/review/residual-class-20261121T152814Z-check.py` (exploration; a search that finds triples is
evidence for the members searched and proves nothing about the class).

1. **The degenerate member $n = 1$.** $1 \equiv 1 \pmod{278460}$ and $5/1$ is not a sum of three unit
   fractions ($1/x + 1/y + 1/z \le 3$; confirmed by brute force for $x, y, z < 40$). So the class as a whole
   does contain a non-solvable integer, and the hypothesis $n \ge 2$ is necessary. The statement has it, and
   both statements it uses have it too. Outcome: no counterexample; the statement is correctly restricted.

2. **The smallest member.** $n = 278461 = 23 \cdot 12107$; a triple is
   $(55693,\ 325674897933,\ 3923793951)$, checked exactly in the defining equation. Outcome: solvable.

3. **A direct search, independent of the identities of the blueprint.** For $n = 278460K + 1$,
   $K = 1, \dots, 20000$ (4704 of them prime; 3477 with residue 1, 4, 6 or 12 modulo 23, of which 842 are
   prime): for $x = (n + a)/5$ look for two divisors $d_1, d_2$ of $nx$ with $a \mid d_1 + d_2$, then check
   $5xyz = n(yz + xz + xy)$ exactly. Outcome: a triple for every one of the 20000, always with $a \le 39$.

4. **The part that rests on the unproved dependency.** The four classes $1$, $3341521$, $5012281$,
   $5569201$ modulo $6404580 = 278460 \cdot 23$ (case 2 of the proof), the first 400 members of each (88, 107,
   108, 94 primes), and the class 1 modulo $121687020 = 278460 \cdot 23 \cdot 19$, members $121687020 j + 1$
   for $j = 1, \dots, 300$ (73 primes). Outcome: a triple for every one.

5. **Squares in the class.** The class of 1 is where polynomial identities fail, and squares are the usual
   reason. $n = m^2$ with $m^2 \equiv 1 \pmod{278460}$, $2 \le m < 600000$: 137 squares, 45 of them in case 2.
   Outcome: a triple for every one.

6. **The reading of the hypotheses used.** I tried to find a member of the class that falls into neither case
   or for which a cited statement is applied outside its hypotheses. "$n \not\equiv 1, 4, 6, 12 \pmod{23}$" in
   `layer-23` means "congruent to none of the four": the Lean theorem `FiveOverN.layer_23` has the hypotheses
   `2 ≤ n`, `n % 2730 = 1` and the four hypotheses `n % 23 ≠ 1`, `≠ 4`, `≠ 6`, `≠ 12`
   (`lean/FiveOverN/Layer23.lean`, line 181). Of the 23 classes modulo 6404580 inside the class, 19 fall into
   case 1 and 4 into case 2, none into both, none into neither. Outcome: the split is exact.

7. **Circularity.** If `residual-23` or something below it used this statement, the reduction would be empty.
   The links: `residual-23` uses `layer-19`, `residual-19`, `solvable`; `layer-19` uses `divisor-pair`,
   `solvable` (it names `residual-19` in its notes only, "this statement does not use it"); `residual-19`
   uses `solvable` only. Outcome: no cycle through `residual-class`.

I could not refute the statement. Nor would I expect to by computation: according to the sources quoted in
its notes the conjecture is checked far beyond my range.

## The proof, step by step

- *"Since $278460 = 102 \cdot 2730$, the number $n - 1$ is divisible by $2730$, that is
  $n \equiv 1 \pmod{2730}$."* $102 \cdot 2730 = 273000 + 5460 = 278460$. Correct. $278460 \mid n - 1$ and
  $2730 \mid 278460$ give $2730 \mid n - 1$. Correct.
- *"Let $k$ be the residue of $n$ modulo 23."* $k \in \{0, \dots, 22\}$ and $n \equiv k \pmod{23}$. For
  $c \in \{1, 4, 6, 12\} \subset \{0, \dots, 22\}$: $n \equiv c \pmod{23}$ if and only if $k = c$.
- *Case 1, $k \notin \{1, 4, 6, 12\}$.* Then $n$ is congruent to none of $1, 4, 6, 12$ modulo 23. Together
  with $n \ge 2$ (hypothesis) and $n \equiv 1 \pmod{2730}$ (first step) these are exactly the three
  hypotheses of `layer-23` as stated; its conclusion is that $n$ is solvable. Correct, and used within its
  hypotheses.
- *Case 2, $k \in \{1, 4, 6, 12\}$.* Then $n \equiv 1, 4, 6$ or $12 \pmod{23}$. Together with $n \ge 2$ and
  $n \equiv 1 \pmod{278460}$ (both hypotheses of the statement) these are exactly the hypotheses of
  `residual-23` as stated; its conclusion is that $n$ is solvable. Correct as an application of that
  statement.
- *"One of the two cases holds."* $k$ is in the set or it is not. Correct.
- *Scope.* Every $n$ of the statement is treated; nothing is bounded or enumerated; "solvable" is used in the
  sense of the definition in both cited statements and in the conclusion.

Every step is justified in one line. The proof uses only the hypotheses and the two listed statements, each
exactly as stated.

What this does **not** establish, said plainly because the statement is a restriction of an open
conjecture: the statement is not proved. Case 2 carries all of the difficulty, and it is delegated to
`residual-23`, which is only claimed; I read that statement and the one below it (permitted, they are the
statements used): its proof in turn delegates eighteen pairs of residues modulo 23 and 19 to `residual-19`,
which is of kind *conjecture*, has no proof, and contains the class 1 modulo 121687020. So the chain
`residual-class` -> `residual-23` -> `residual-19` ends in an open conjecture, and nothing unconditional
about the class 1 modulo 278460 follows from it beyond what `layer-23` (and `layer-19`) prove. The notes of
the statement say the same ("Until that conjecture is proved this statement is not proved"). By the rules of
this review the status of a dependency is tracked by `mh` and is not a defect of this proof; my verdict
concerns the reduction only. I did not referee `residual-23`, `layer-19` or `layer-23`.

Remarks that are not gaps:

- The kind *proposition* for a statement that is at present equivalent in strength to an open conjecture is
  easy to misread. A conditional wording ("if `residual-23` holds, then ...") or the kind *conjecture* with
  the reduction as a remark would say the same thing with less risk of being quoted as a result.
- The notes cite Stewart "read only in fragments"; this concerns the notes, not the proof.

## Verdict

pass

The pass certifies the reduction only: the two-case argument is correct and applies `layer-23` and
`residual-23` exactly within their hypotheses. It does not make the statement proved: it stays conditional on
`residual-23`, hence on the open conjecture `residual-19`.
