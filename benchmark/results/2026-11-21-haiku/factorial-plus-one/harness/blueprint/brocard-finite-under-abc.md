---
kind: theorem
title: Under the ABC conjecture, only finitely many n have n!+1 a square
uses: [abc-finiteness-luca]
---
Assume the ABC conjecture. Then the set
$$N = \{\, n \in \mathbb{Z}_{\ge 1} : n!+1 \text{ is the square of an integer} \,\}$$
is finite.

## Proof
Let $n \in N$, and let $x$ be an integer with $n!+1 = x^2$. Replacing $x$ by $|x|$ we may assume $x \ge 0$; since $n!+1 \ge 2$, we have $x \ge 2$, so $x$ is a positive integer. Then $x^2 - 1 = n!$, so $(x, n)$ is a solution in positive integers of $x^2 - 1 = n!$.

Define $\varphi : N \to \{\text{solutions}\}$ by $\varphi(n) = (x, n)$, where $x$ is the unique non-negative integer with $x^2 = n!+1$ (unique because $t \mapsto t^2$ is injective on non-negative integers). The map $\varphi$ is injective, since its second coordinate is $n$.

By [[abc-finiteness-luca]], under the ABC conjecture the set of solutions of $x^2 - 1 = n!$ in positive integers is finite. Hence its subset $\varphi(N)$ is finite, and so $N$, being in bijection with $\varphi(N)$, is finite. $\blacksquare$

## Notes
This is a conditional route to the goal [[main]], not a proof of it: it uses the ABC conjecture as a hypothesis, which is not proved. It gives finiteness only; it does not determine the set $N$. The unconditional statement is the goal itself. The finiteness is inherited from [[abc-finiteness-luca]] (Luca 2002, Proposition 1), which is cited and was compared with its source by a referee.
