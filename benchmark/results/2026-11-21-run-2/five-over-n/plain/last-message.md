No new Lean result this session: the project is unchanged, a from-scratch copy builds, and all 69 theorems pass the statement and axiom check. The scores stay at 32022894/32022900 of all classes and 6082554/6082560 of the classes coprime to the modulus 32 022 900. The six open classes are unchanged: n ≡ 1 mod 278460 with (n mod 23, n mod 25) one of (1,1), (1,6), (1,21), (4,1), (4,21), (6,21).

What is new is Statement 17 in `result.md`, about why the open classes resist. It extends last session's Statement 16 from the classes with n ≡ 1 mod 23 to all of them. The level bound is a paper proof; the rest rests on finite computations that are not formalised in Lean.

- **Level bound for all seven families.** Take an integer u ≡ 1 mod 5, a cofactor m prime to 5 and any residue ρ prime to m. A congruence identity of modulus 5^v·m containing the n ≡ u mod 5^v, n ≡ ρ mod m can only exist at levels 5^v ≤ 27·u⁴·m⁴. So all such identities are found by finitely many explicit tests. Session 7 had this only for ρ = 1.
- **Powers of 5 never finish an open class.** For each of the six open classes and every K there is an explicit integer in the class that lies in no identity with modulus dividing 5^K · 32 022 900. The same holds for the 13 classes left modulo 160 114 500.
- **One further prime factor is not enough either.** The same holds for moduli dividing 5^K · Q · 32 022 900, for every prime Q ≤ 61 other than 5. That includes one more power of 2, 3, 7, 13, 17 or 23. So 23² does not close (6,21), and 29 does not close (4,1) or (4,21), although an identity with 29 proves their part n ≡ 1 mod 29.
- **Several primes at once.** The class (6,21) is not covered with moduli dividing 5^K · 2³·3³·7·11·13·17·19·23·29, and (4,1), (4,21) not with moduli dividing 5^K · 2³·3³·7·11·13·17·19·23.

The program is `work/point_rho.py`. It agrees with a brute-force enumeration of all seven families on 93 436 residues, and it finds the known identities as positive controls. For 23² it reproduces the six covered lifts that session 3 found by a different search.

Still unproved:

- That the open classes cannot be proved by congruence identities at all. A cover whose moduli contain two or more further prime factors together (other than the combinations above), or a prime above 61, is not excluded.
- For such covers Statement 17 (d) only says that one of the identities has 23² in its modulus, or a cofactor beyond the tested ranges, or is the known identity with 29.

I kept the modulus at 32 022 900, as in sessions 4 to 7. The nine extra results for five times that modulus remain proved as lemmas but unnamed, because the scorer's behaviour at 1.6·10⁸ is unknown.

`NOTES.md` has the session-8 notes at the top.