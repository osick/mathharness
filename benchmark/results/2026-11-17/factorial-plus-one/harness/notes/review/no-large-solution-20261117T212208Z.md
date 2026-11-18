## Statement in my words

For every integer n with n > 200000 there is no integer m with n! + 1 = m^2. (Brocard's problem restricted to
n > 200000.) The proposition is a conditional reduction: its proof derives it from the lemma
`brocard-unitary-split` and the open conjecture `no-large-unitary-split`.

## Attempts to break it

1. Direct counterexample: the statement is the tail of Brocard's problem. No solution beyond n = 7 is known;
   published searches (Berndt and Galway, n < 10^9) found none. A refutation would require an n > 200000
   with n! + 1 a square, which I cannot produce and which is not expected to exist. Outcome: no
   counterexample.
2. Mismatch between the dependencies' hypotheses and the use made of them: checked whether the lemma's
   hypothesis n >= 4 holds (yes, n > 200000), whether its N, e_p, S, D_S are defined exactly as in the
   conjecture (yes: N = n!/4, e_p = v_p(N), S a set of primes p <= n, D_S = prod p^{e_p}, condition
   |D_S - N/D_S| = 1 - word for word the same), and whether the conjecture's range n > 200000 covers the n in
   the proof (yes, identical). Outcome: no mismatch.
3. Degenerate S (empty set, D_S = 1, or S = all primes, D_S = N): would need N = 2, i.e. n! = 8, impossible;
   in any case such S is still covered by the conjecture's "no set S". Outcome: nothing.

## The proof, step by step

1. Assume n > 200000 and n! + 1 = m^2. Fine.
2. n >= 4, so the lemma applies; its direction 1 => 3 yields a set S of primes <= n with |D_S - N/D_S| = 1,
   with N, e_p, D_S exactly as defined there. Correct use of the lemma within its hypotheses.
3. The conjecture `no-large-unitary-split`, for this same n > 200000, says no such S exists. Contradiction.
   Correct use of the stated conjecture, within its bound.
4. Hence no such n. Valid.

The derivation is a correct reduction. Its truth rests entirely on `no-large-unitary-split`, which is an open
conjecture (equivalent to Brocard's problem for n > 200000) and on the claimed lemma; per the review rules the
status of dependencies is tracked by mh, not by this review. This review certifies only that the statement
follows from the listed statements as stated; it does not certify that the statement is proved.

## Verdict

pass - the reduction is correct; the statement is only as proved as the open conjecture `no-large-unitary-split` it depends on.
