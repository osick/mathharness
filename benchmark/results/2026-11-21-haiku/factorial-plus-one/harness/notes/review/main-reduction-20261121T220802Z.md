# Referee report: main-reduction

## Statement in my words

Let N = {n >= 1 : n! + 1 is a perfect square}. The lemma says: if no integer n >= 2001 lies in N, then N = {4, 5, 7}. The statement is a conditional. Its only hypothesis is "N contains no n >= 2001". Nothing is assumed about n <= 2000 beyond what the cited computation gives.

## Attempts to break it

1. Small cases by hand. 1! + 1 = 2 and 2! + 1 = 3 and 3! + 1 = 7 are not squares. 4! + 1 = 25 = 5^2, 5! + 1 = 121 = 11^2, 6! + 1 = 721 (26^2 = 676 and 27^2 = 729, so not a square), 7! + 1 = 5041 = 71^2. So the set of n <= 7 in N is exactly {4, 5, 7}, which agrees with the claimed computation. No counterexample to the conditional.
2. Logical check of the implication. The hypothesis excludes n >= 2001 from N. The computation covers 1..2000 and gives N cap {1..2000} = {4, 5, 7}. The union of the two parts is all of Z_{>=1}, so N = {4, 5, 7}. A counterexample would need an n >= 2001 in N, which the hypothesis forbids, so there is no way to break the implication itself.
3. Degenerate cases: the lemma has no empty, zero or equality edge cases beyond n = 1, which was checked in attempt 1.

## The proof, step by step

1. "Let n be a positive integer with n <= 2000. By [small-cases-computation], n!+1 is a square iff n in {4,5,7}." This is a finite check of 2000 values. I did not rerun it. I checked n <= 7 by hand and they agree. The computation is listed under "What it may use" as verified, so I accept it as stated.
2. "So N cap {1..2000} = {4,5,7}." This follows from step 1.
3. "Let n >= 2001. By the assumption, n not in N." This is exactly the hypothesis.
4. "Hence N = {4,5,7} union (N cap {n >= 2001}) = {4,5,7}." The union uses that {1..2000} and {n >= 2001} partition Z_{>=1}, and that the second part is empty by step 3. This is valid.

Scope: the statement is conditional, and the proof proves exactly that conditional. It does not claim the hypothesis, which is the open statement tail-beyond-2000. So the lemma is correctly scoped as written. The unconditional question "is N = {4,5,7}?" stays open and is not claimed here.

## Verdict

pass: the implication "if no n >= 2001 lies in N, then N = {4, 5, 7}" is proved correctly, using only the cited computation for n <= 2000 and the hypothesis for n >= 2001. The unconditional result depends on the open statement tail-beyond-2000 and is not established by this lemma.
