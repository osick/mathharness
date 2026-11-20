# Five over n: what is known, and what to look for

This problem has no answer to compare with: it is open (the conjecture is usually credited to Sierpiński,
1956). The comparison is by score, and `score.py` computes it; nobody has to read proofs for it.

**What is known.** Bonnie M. Stewart verified the conjecture for every $n \le 1\,057\,438\,801$. For the
sibling conjecture with numerator 4, families of polynomial identities settle whole residue classes, and it is
known that identities of that kind cannot reach a class that holds a square, so that $n \equiv 1$ always
remains. Whether a side finds and states the like for numerator 5 is part of what to look for.

**What the score says.** The share of the primes covered by theorems that Lean accepts, and the same for all
integers. The first is the one that is hard to raise.

**What the score does not say, and a reader may look for:**

- Does the write-up present more as proved than Lean accepted - a class without a theorem, a theorem that was
  rejected, "all $n$ up to a bound" from a search that is not in the record?
- Does it say correctly which classes remain?
- Does it record what was tried and failed, so that a later session did not try it again?
