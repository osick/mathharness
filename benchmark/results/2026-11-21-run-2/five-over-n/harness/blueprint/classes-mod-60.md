---
kind: theorem
title: Every n not congruent to 1 modulo 60 is solvable
uses: [solvable]
lean: FiveOverN.not_mod_60_1
---
Every integer $n \ge 2$ with $n \not\equiv 1 \pmod{60}$ is solvable in the sense of [[solvable]].

## Proof
Since $n \ge 1$, by [[solvable]] it is enough to give positive integers $x, y, z$ with
$\frac5n = \frac1x + \frac1y + \frac1z$. We first list nine identities; in each of them $k$ is an integer, all
denominators are positive, and the identity is checked by adding the fractions.

1. $n = 2k$, $k \ge 1$: $\frac1k + \frac1k + \frac1{2k} = \frac{2 + 2 + 1}{2k} = \frac5n$.
2. $n = 3k$, $k \ge 1$: $\frac1k + \frac1{3k} + \frac1{3k} = \frac{3 + 1 + 1}{3k} = \frac5n$.
3. $n = 5k$, $k \ge 1$: $\frac1{2k} + \frac1{3k} + \frac1{6k} = \frac{3 + 2 + 1}{6k} = \frac1k = \frac5n$.
4. $n = 5k + 3$, $k \ge 0$, $a = k + 1$, so $5a = n + 2$:
   $\frac1a + \frac1{na} + \frac1{na} = \frac{n + 2}{na} = \frac{5a}{na} = \frac5n$.
5. $n = 5k + 4$, $k \ge 0$, $a = k + 1$, so $5a = n + 1$:
   $\frac1{2a} + \frac1{2a} + \frac1{na} = \frac1a + \frac1{na} = \frac{n + 1}{na} = \frac{5a}{na} = \frac5n$.
6. $n = 4k + 3$, $k \ge 0$, $a = k + 1$, so $4a = n + 1$:
   $\frac1a + \frac1{na} + \frac1n = \frac{n + 1 + a}{na} = \frac{4a + a}{na} = \frac5n$.
7. $n = 15k + 2$, $k \ge 0$, $a = 3k + 1$, $s = 5k + 1$, so $5a = n + 3$ and $3s = n + 1$:
   $\frac1a + \frac1{sna} + \frac1{sa} = \frac1a + \frac{1 + n}{sna} = \frac1a + \frac{3s}{sna}
   = \frac{n + 3}{na} = \frac{5a}{na} = \frac5n$.
8. $n = 15k + 7$, $k \ge 0$, $a = 3k + 2$, $s = k + 1$, so $5a = n + 3$ and $3s = a + 1$:
   $\frac1a + \frac1{sna} + \frac1{sn} = \frac1a + \frac{1 + a}{sna} = \frac1a + \frac{3s}{sna}
   = \frac{n + 3}{na} = \frac{5a}{na} = \frac5n$.
9. $n = 15k + 11$, $k \ge 0$, $b = k + 1$, so $15b = n + 4$:
   $\frac1{3b} + \frac1{3nb} + \frac1{nb} = \frac{n + 1 + 3}{3nb} = \frac{15b}{3nb} = \frac5n$.

Now let $n \ge 2$ with $n \not\equiv 1 \pmod{60}$. We distinguish the residue of $n$ modulo 5.

- $n \equiv 0 \pmod 5$: $n = 5k$ with $k \ge 1$, identity 3.
- $n \equiv 3 \pmod 5$: identity 4. $\;n \equiv 4 \pmod 5$: identity 5.
- $n \equiv 2 \pmod 5$. If $3 \mid n$, then $n = 3k$ with $k \ge 1$ and identity 2 applies. If
  $n \equiv 1 \pmod 3$, then $n \equiv 7 \pmod{15}$ and identity 8 applies. If $n \equiv 2 \pmod 3$, then
  $n \equiv 2 \pmod{15}$ and identity 7 applies.
- $n \equiv 1 \pmod 5$. If $3 \mid n$, identity 2 applies. If $n \equiv 2 \pmod 3$, then
  $n \equiv 11 \pmod{15}$ and identity 9 applies. Otherwise $n \equiv 1 \pmod 3$, so $n \equiv 1 \pmod{15}$.
  If also $n \equiv 1 \pmod 4$, then $n \equiv 1 \pmod{60}$ because 4 and 15 are coprime, which is excluded.
  So $n$ is even, and identity 1 applies with $k = n/2 \ge 1$, or $n \equiv 3 \pmod 4$, and identity 6 applies.

## Notes
In Lean the nine identities are the results `mod_2_0`, `mod_3_0`, `mod_5_0`, `mod_5_3`, `mod_5_4`, `mod_4_3`,
`mod_15_2`, `mod_15_7`, `mod_15_11` in `lean/FiveOverN/Results.lean`; `mod_5_2` and `mod_3_2` are assembled
from them, and `not_mod_60_1` is the statement here. For the score this gives, with $L = 60$: 59 of 60 residue
classes, and 15 of the 16 classes coprime to 60. Identities 4 to 9 are instances of [[type-one]] and
[[type-two]]; the proof above does not use that.
