---
kind: lemma
title: The set {4, 5, 7} follows from the computation up to 2000 and the tail beyond 2000
uses: [small-cases-computation, tail-beyond-2000]
---
Let $N = \{\, n \in \mathbb{Z}_{\ge 1} : n!+1 \text{ is the square of an integer} \,\}$. Then $N = \{4, 5, 7\}$,
provided that no integer $n \ge 2001$ lies in $N$.

## Proof
Assume that no integer $n \ge 2001$ lies in $N$. We show $N = \{4, 5, 7\}$ by splitting $\mathbb{Z}_{\ge 1}$ into two
parts.

Let $n$ be a positive integer with $n \le 2000$. By [[small-cases-computation]], $n!+1$ is a perfect square if and
only if $n \in \{4, 5, 7\}$. So $N \cap \{1, \dots, 2000\} = \{4, 5, 7\}$.

Let $n \ge 2001$. By the assumption, $n \notin N$.

Hence $N = \{4, 5, 7\} \cup (N \cap \{n \ge 2001\}) = \{4, 5, 7\}$. $\blacksquare$

## Notes
This lemma does not prove [[main]]. It moves the crux: once the tail is excluded, the Brocard set is exactly
$\{4,5,7\}$. The tail statement [[tail-beyond-2000]] is open, and it is the whole of what remains of [[main]].
