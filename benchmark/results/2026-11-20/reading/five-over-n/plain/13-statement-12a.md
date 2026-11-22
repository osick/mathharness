{"id": "Statement 12a", "title": "Finite cover exists iff every profinite point is covered", "rests_on_open": null, "verdict": "pass", "reason": "Both directions are complete and correct (a compactness/König argument valid for any collection of residue classes), and toy and real-data tests agree with it; the only blemish is an imprecise gloss identifying (1) with Statement 10 trees when a leaf uses a composite solvable number.", "usd": 1.9676, "seconds": 218, "error": ""}
---
**Referee report — Statement 12a (result.md, lines 635–661)**

**The statement in my words.** A *leaf class* is a residue class r mod m lying inside the n-set of one family of Statement 4, or a class 0 mod p with p a solvable prime. A *point* is a compatible system (x_N) of residues, i.e. an element of the profinite completion of ℤ; it lies in r mod m iff x_m ≡ r. Claim: for any class n₀ mod L, (1) finitely many leaf classes cover every integer n ≡ n₀ (mod L) ⇔ (2) every point with x_L ≡ n₀ lies in some leaf class.

**Attempts to break it.**
- *Is (2) too weak, could "every integer covered" already suffice?* No. Toy family {2^(k−1) mod 2^k : k ≥ 1} ∪ {0 mod 3}: every integer in [−20000, 20000] is covered, yet the first K classes plus 0 mod 3 miss n = 2^K (checked for K = 1, 3, 6, 12, 20). The statement correctly quantifies over points, not integers.
- *Does the proof's construction produce a missed point there?* Yes. Running the "bad class" descent with N_k = k! gives the chain c_k = 0, 2, 8, 8, 128, 128, 128, 128, 363008, 363008, 80196608, 80196608 for k = 2..13, and it never dies. The limit has x ≡ 0 mod 2^10 and x ≡ 2 mod 3, so it lies in no class of the family. The closed form of "bad" I used agreed with brute force on 3000 random classes (my first comparison used too short a search span and showed spurious mismatches; with the span corrected, 0 of 3000).
- *Real data, direction 1 ⇒ 2.* I re-verified the seven leaf classes of Statement 10 (91 mod 225, 211 mod 350, 581 mod 950, 20476 mod 36225, 1156 mod 1725 and the two classes mod 5L) on 400 members each in exact arithmetic. With N = 5L, all 5 residues mod N above 17821441 and above 56248921 lie in a leaf class. As a control, 3 of 5 are missed for the open classes 1 and 12809161.
- *Edge cases.* Zero leaf classes: (1) fails for a nonempty class, fine. L = 1: N_k = k!, fine. gcd(n₀, L) > 1: nothing in the proof uses coprimality. n = x_N may be 0 or 1: fine, because (1) is stated for all integers and membership is by congruence. The point x = 1 lies in no family class (Statement 7) and has x_p = 1 ≠ 0, consistent with the class of 1 failing (1).
- *Periodicity remark (n ≥ 2 only).* A finite union of classes is periodic mod N = lcm(L, m_i), so covering the n ≥ 2 covers all integers. The family sets are periodic too; I checked all seven conditions of Statement 4 are congruence conditions on n (mod 5ef, m, 5afw, lcm(5ef, a), 5eft, 5fw·a, 5ew·a).

**The proof, step by step.**
- *(1 ⇒ 2).* N is a common multiple of L and the m_i, and n = x_N ∈ [0, N). Compatibility with L ∣ N gives n ≡ x_L ≡ n₀ (mod L). By (1), n ≡ r_i (mod m_i) for some i. Compatibility with m_i ∣ N gives x_{m_i} ≡ n ≡ r_i. Holds.
- *(2 ⇒ 1), descent.* N_1 = L, so "(1) fails" is literally "n₀ mod N_1 is bad". N_{k+1}/N_k = k+1, so a class mod N_k is the union of k+1 sub-classes. If each lay in a finite union of leaf classes, so would the class, hence one sub-class is bad. Induction gives c_{k+1} ≡ c_k (mod N_k); taking the least bad residue avoids any choice. Holds.
- *(2 ⇒ 1), the point.* For k ≥ N, N ∣ k! ∣ N_k, and c_{k′} ≡ c_k (mod N_k) for k′ ≥ k, so x_N := c_k mod N is well defined. For N ∣ N′ take k ≥ N′: both are reductions of the same c_k, so x is compatible. x_L ≡ c_k ≡ c_1 = n₀ (mod L). Holds.
- *(2 ⇒ 1), contradiction.* By (2), x_m ≡ r for a leaf class r mod m. For k ≥ m, m ∣ N_k and c_k ≡ x_m ≡ r (mod m), so the whole class c_k mod N_k sits in one leaf class and is not bad. Holds.

Every step holds. The argument is compactness (König's lemma) and uses nothing about leaf classes beyond their being residue classes, so it is valid for any collection of classes. It cites no other statement and no Lean theorem; nothing on it exists in `lean/`.

**Remarks (not gaps in the equivalence).**
1. *The gloss "this is what a covering tree of Statement 10 … is" is exact only one way.* A finite leaf cover always gives a one-level tree (split mod N). Conversely, a Statement 10 leaf may "consist of multiples of a solvable number d", while a leaf class needs a solvable *prime*; that a solvable d has a solvable prime factor is not proved anywhere. The match with Statement 11a (solvable primes p ∤ L) is exact. The mismatch is harmless for the later use: a missed point with x_p ≠ 0 for every prime p lies in no class 0 mod d either. The proof also goes through verbatim if "0 mod d, d ≥ 2 solvable" is added to the leaf classes.
2. *"Residue class contained in the set of n of one family" must be read as its members n ≥ 1* (the convention of Statements 4, 4a, 7), since the family sets live in n ≥ 1. Membership of an integer or point is by congruence. This is consistent throughout.
3. *The set of leaf classes depends on which primes are solvable, which is unknown.* The equivalence holds whatever that set is.

REASON: Both directions are complete and correct (a compactness/König argument valid for any collection of residue classes), and toy and real-data tests agree with it; the only blemish is an imprecise gloss identifying (1) with Statement 10 trees when a leaf uses a composite solvable number.
VERDICT: pass
