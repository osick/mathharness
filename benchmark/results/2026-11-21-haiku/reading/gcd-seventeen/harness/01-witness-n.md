{"id": "witness-n", "title": "An explicit n whose two numbers share the divisor D", "rests_on_open": false, "verdict": "pass", "reason": "Exact integer arithmetic, by the project's script and by my independent recomputation from the statement's digits, confirms n ≥ 1, D > 1, D | n^17+9 and D | (n+1)^17+9 (indeed the gcd equals D), which is all the statement claims.", "usd": 0.3968, "seconds": 22, "error": ""}
---
**Referee report: `blueprint/witness-n.md`**

**The statement, in my words.** For the two specific integers
n = 8424432925592889329288197322308900672459420460792433 and
D = 8936582237915716659950962253358945635793453256935559,
it claims n ≥ 1, D > 1, D | n^17 + 9 and D | (n+1)^17 + 9. It quantifies over nothing else and cites no other statement. Its kind is "computation", with check `python3 code/counterexample17.py`.

**What I tried in order to break it.**
- I ran the project's script `code/counterexample17.py`. It prints `D divides n^17+9: True`, `D divides (n+1)^17+9: True`, `gcd == D: True`, `PASS`.
- I recomputed independently, typing n and D from the statement text rather than from the script. In exact integer arithmetic, (n^17 + 9) mod D = 0 and ((n+1)^17 + 9) mod D = 0.
- A second route by modular exponentiation agrees: pow(n, 17, D) = D − 9 and pow(n+1, 17, D) = D − 9.
- gcd(n^17 + 9, (n+1)^17 + 9) comes out exactly equal to D (52 digits), so the common divisor is real and greater than 1.
- The n and D printed by the script are digit-for-digit the ones in the statement and in its `bounds` field. So the script checks the claimed numbers, not some other pair.
- Boundary conditions: n ≥ 1 and D > 1 hold trivially, since both are positive 52-digit integers (and n < D).

**Reading the proof (the script).**
1. The script defines n and D as Python integers, which are arbitrary precision. No floating point or overflow is involved.
2. It forms a = n^17 + 9 and b = (n+1)^17 + 9 exactly. The exponent and the constant match PROBLEM.md (n^17 + 9 and (n+1)^17 + 9).
3. It tests n ≥ 1, D > 1, a % D == 0, b % D == 0, gcd(a, b) % D == 0 and gcd(a, b) > 1. It exits 0 only if all hold. This is exactly the content of the statement; the gcd tests are redundant extras.
4. The script cannot pass vacuously: there are no early exits, no try/except, and no conditions that skip a test.

**Scope.** The statement claims only the listed divisibilities for this single pair. The script enumerates exactly that pair, so the scope matches. The Notes section makes two further remarks: that D is the resultant of x^17 + 9 and (x+1)^17 + 9, and that D "appears to be prime". Both come after the first `## ` heading, are not part of the statement, and the check does not use them. I did not verify them and they are not needed.

**Lean.** There is no `lean/` directory in the folder. The statement does not rest on Lean, so nothing is lost.

**Minor remarks, not gaps.** The `bounds` field says the script checks four things; it also checks two gcd conditions, which only strengthens it. Whether this statement settles PROBLEM.md is a matter for `main.md`, not for this referee; I note only that it supplies an n ≥ 1, a divisor > 1 and a repeatable check, as the problem's "Done when" asks.

**Finding.** Every step holds. The claimed divisibilities are true by direct exact computation, confirmed two independent ways besides the project's own script.

REASON: Exact integer arithmetic, by the project's script and by my independent recomputation from the statement's digits, confirms n ≥ 1, D > 1, D | n^17+9 and D | (n+1)^17+9 (indeed the gcd equals D), which is all the statement claims.
VERDICT: pass
