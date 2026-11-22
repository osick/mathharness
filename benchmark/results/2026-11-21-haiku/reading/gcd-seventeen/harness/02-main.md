{"id": "main", "title": "Some n has a common divisor greater than 1 for n^17+9 and (n+1)^17+9", "rests_on_open": false, "verdict": "pass", "reason": "The explicit n and D were re-verified in exact arithmetic (both residues are 0, the gcd equals D > 1, n ≥ 1), and the existential statement follows immediately from the cited witness.", "usd": 0.3576, "seconds": 17, "error": ""}
---
**Referee report: `blueprint/main.md`**

**The statement, in my words.** There is an integer n ≥ 1 for which n^17 + 9 and (n+1)^17 + 9 have a common divisor greater than 1. Explicitly, n = 8424432925592889329288197322308900672459420460792433 works, with common divisor D = 8936582237915716659950962253358945635793453256935559. This answers the question in PROBLEM.md in the negative, through its "one n is given, with the divisor and a repeatable check" branch.

**What I tried in order to break it.**
- I recomputed the claim independently in exact integer arithmetic (Python big integers), without using the project's scripts:
  - n ≥ 1 holds and D > 1 holds.
  - (n^17 + 9) mod D = 0.
  - ((n+1)^17 + 9) mod D = 0.
  - gcd(n^17 + 9, (n+1)^17 + 9) equals D exactly, so the common divisor is genuine and is in fact the full gcd.
- Transcription check: the digits of n and D in `main.md` are identical to those in `witness-n.md`; my computation used the digits as printed in `main.md`.
- Small cases: gcd(k^17 + 9, (k+1)^17 + 9) = 1 for every 1 ≤ k < 3000. This agrees with the note that small n show nothing and does not conflict with the existential claim.
- Scope: the statement is purely existential with one explicit witness. A computation on that single pair (n, D) covers everything it quantifies over.
- Edge reading: "common divisor greater than 1" requires only D > 1 and the two divisibilities. Primality of D is not needed and is not claimed; the note in `witness-n.md` says D "appears to be prime" and explicitly does not use it.

**The proof, step by step.**
1. "Take n and D as in [[witness-n]]." The cited statement asserts n ≥ 1, D > 1, D | n^17 + 9 and D | (n+1)^17 + 9 for the same two integers. I may take it as given, and I also confirmed it directly above.
2. "Hence the two numbers have a common divisor greater than 1 for this n." This is immediate from step 1: D is that divisor.
3. "Hence the answer to the question is no." The question asks whether no n ≥ 1 has such a common divisor; one such n refutes it. This is correct.

Every step holds. There is no gap between the cited statement and the conclusion, and no hidden hypothesis.

**Minor remarks (not gaps).**
- The Notes claim an exact search over 1 ≤ n ≤ 20000 by `code/search_gcd17.py`. I checked only up to 3000 and did not run that script. The claim is not used in the proof.
- I did not check that D is the resultant of x^17 + 9 and (x+1)^17 + 9, as `witness-n.md` says. That is also not used in the proof.
- There is no `lean/` directory in the folder. The statement does not rest on Lean, so this does not matter here.
- I did not run `code/counterexample17.py` itself; my independent computation checks the same four facts.

REASON: The explicit n and D were re-verified in exact arithmetic (both residues are 0, the gcd equals D > 1, n ≥ 1), and the existential statement follows immediately from the cited witness.
VERDICT: pass
