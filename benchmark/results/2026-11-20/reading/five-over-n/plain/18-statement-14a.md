{"id": "Statement 14a", "title": "Uncovered point P_c implies no finite cover of class", "rests_on_open": null, "verdict": "pass", "reason": "P_c is verified to be a point of n₀ mod L that is a unit at every prime, so by the cited 12a (1 ⇒ 2) any finite leaf cover would put it in a family class; every step checks and no counterexample to the conditional is possible.", "usd": 1.4665, "seconds": 127, "error": ""}
---
I've finished checking Statement 14a (definitions, the cited criterion 12a, and the numbers); here is the report.

## Referee report: Statement 14a (`result.md`, line 1040)

**The statement in my words.** Take q = 19, c ∈ {2, 7, 10, 11}, and let P_c be the profinite point that is c modulo every power of 19 and 1 modulo every N prime to 19. Let n₀ be the matching one of 83259541, 12809161, 19213741, 102473281, and L = 121687020. If no residue class contained in the n-set of a single family of Statement 4 (a "family class") contains P_c, then the integers n ≡ n₀ (mod L) are not contained in any finite union of leaf classes. Leaf classes are family classes together with the classes 0 mod p for solvable primes p. In particular no covering tree of Statement 10 would exist for n₀.

**What I tried in order to break it.**
- **Is P_c in the class n₀ mod L?** L = 278460·19·23 = 4·9·5·7·13·17·19·23 = 121687020. Each n₀ is ≡ 1 mod 278460·23, and n₀ mod 19 is 2, 7, 10, 11 for 83259541, 12809161, 19213741, 102473281 in that order. The unique residue mod L that is 1 mod 278460·23 and c mod 19 is exactly that n₀ in all four cases, so the pairing in the Notation is right.
- **Is the hypothesis ever false?** Yes, for c = 7, as the write-up's own Correction says. I confirmed it: the B4 letters (a, e, w) = (107939, 42, 2) give the class 5651101 mod 45334380 = 125580·361, with r ≡ 1 mod 125580 and r ≡ 7 mod 361. The identity 5efwt = n(t+f)+e and 5/n = 1/(efw)+1/(nfwt)+1/(ewt) hold exactly, with positive integer f and t, on its first 2000 members. P_7 reduced modulo lcm(m, L) is 1229679361, which lies both in 12809161 mod L and in this class. So 14a is vacuous for c = 7; that does not contradict a conditional.
- **Positive control of the criterion.** The class 17821441 mod L is covered by the five leaves of Statement 10, and 17821441 ≡ 1 mod 278460, ≡ 11 mod 19, ≡ 6 mod 23. The point that is 11 at 19, 6 at 23 and 1 elsewhere reduces to 382882501 mod 5L and lies in the leaf B4 (1449, 5, 1), i.e. 20476 mod 36225. The direction 1 ⇒ 2 behaves as claimed on real data.
- **Edge cases.** P_c is a unit at every prime (c ≢ 0 mod 19), so it lies in no class 0 mod d for any d ≥ 2. Whether "contained in" refers to all integers or only n ≥ 2 makes no difference: a finite union of residue classes is periodic modulo the lcm N of the moduli, so n + kN ≥ 2 lies in the same classes as n.

**The proof, step by step.**
1. **P_c is a point.** Its residue mod N is fixed by "c mod 19^{v₁₉(N)}, 1 mod the 19-free part of N", which is compatible under N ∣ N′. Holds.
2. **(P_c)_L ≡ n₀ (mod L).** Checked numerically above. Holds.
3. **12a, 1 ⇒ 2.** This is cited and may be taken as given; I also read its proof, which is three lines. With N a common multiple of L and the leaf moduli m_i, the integer n = x_N is ≡ n₀ mod L, so n ≡ r_i mod m_i for some i, and x_{m_i} ≡ x_N ≡ r_i. So a finite cover of n₀ mod L by leaf classes forces P_c into a leaf class. Holds.
4. **The leaf class is not 0 mod p.** (P_c)_p is 1 for p ≠ 19 and c ≠ 0 for p = 19. Holds.
5. **So the leaf class is a family class,** contradicting the hypothesis. The contrapositive is 14a. Holds.
6. **The closing sentence about covering trees.** Statement 10 allows a leaf that "consists of multiples of a solvable number d", which is slightly wider than "0 mod p, p a solvable prime". It makes no difference here: such a leaf lies in 0 mod d with d ≥ 2, and P_c is a unit, so step 4 still applies. A tree is a finite set of classes covering n₀ mod L, so step 3 applies verbatim. Holds.
7. **The remark after 14a.** "r mod m contains P_x iff r ≡ x mod Q and r ≡ 1 mod m₂" is the definition of "lies in" plus the Chinese remainder theorem. "k ≥ 1 for a family class" is Statement 7: with k = 0 the class would be 1 mod m. Holds.

**Minor points, not gaps.**
- "Family class" is never formally defined. Its meaning, a leaf class of the first kind, is unambiguous from 11a, the Definitions of Section 12, and 12b.
- 14a is only a reduction. Its hypothesis is refuted for c = 7 and open for c = 2, 10, 11, and the write-up says so. It gives no unconditional "no cover" result and does not claim one.
- 14a does not rest on Lean; nothing in `lean/` is used.

REASON: P_c is verified to be a point of n₀ mod L that is a unit at every prime, so by the cited 12a (1 ⇒ 2) any finite leaf cover would put it in a family class; every step checks and no counterexample to the conditional is possible.
VERDICT: pass
