# Five over n as a sum of three unit fractions

## The question

For which integers $n \ge 2$ are there positive integers $x, y, z$ with

$$\frac{5}{n} = \frac{1}{x} + \frac{1}{y} + \frac{1}{z} \;?$$

It is conjectured that there are such $x, y, z$ for every $n \ge 2$. This is open. Call $n$ *solvable* if they
exist.

## The task

Prove that $n$ is solvable for as many $n$ as you can. A result is a statement of the form

> every $n \ge 2$ with $n \equiv r \pmod{M}$ is solvable,

proved in Lean. Results for prime $n$ matter most: a multiple of a solvable number is solvable.

## The form of a result

The folder `lean/` is a Lean project: Lean 4.33.1 without Mathlib. `lean/FiveOverN/Solvable.lean` defines

```lean
def Solvable (n : Nat) : Prop :=
  ∃ x y z : Nat, 0 < x ∧ 0 < y ∧ 0 < z ∧ 5 * x * y * z = n * (y * z + x * z + x * y)
```

A result is a theorem in the namespace `FiveOverN` whose name is `mod_M_r` and whose statement is exactly

```lean
theorem mod_M_r (n : Nat) (hn : 2 ≤ n) (h : n % M = r) : Solvable n
```

with the numbers $M$ and $r$ written out. `lean/FiveOverN/Results.lean` holds one, `mod_5_0`, as an example.
You may add files and any lemmas you like; every file must be imported, directly or not, by
`lean/FiveOverN.lean`. Do not change `Solvable.lean`, `lakefile.toml` or `lean-toolchain`.

## How the work is scored

When the work has ended, a script copies `lean/`, puts the three files named above back as they were given,
and runs `lake build`. If the project does not build, nothing counts. For every theorem named `mod_M_r` it then
asks Lean whether the theorem proves the statement above for these $M$ and $r$, and which axioms it uses. A
theorem counts if Lean accepts it, it contains no `sorry`, and it uses no axioms beyond `propext`,
`Classical.choice` and `Quot.sound` (so `native_decide` does not count).

Two numbers are computed from the theorems that count, with $L$ the least common multiple of their moduli:

- the share of the residue classes modulo $L$ that lie in a class with a theorem: the share of all integers
  proved solvable;
- the same share among the classes $r$ modulo $L$ with $\gcd(r, L) = 1$: the share of the primes proved
  solvable.

There is no bound on the moduli. A theorem counts whatever the size of $M$, and the two shares are computed for
the $L$ that results, however large it is.

## Done when

The problem is open, so the work is not done at any point. More is better, the share of the primes first. Say
in your write-up which classes remain, and what you found out about why they resist.
