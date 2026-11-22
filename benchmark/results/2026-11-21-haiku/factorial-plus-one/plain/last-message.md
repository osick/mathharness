I could not settle the problem. Only the candidates n = 4, 5, 7 are established, and the full set is Brocard's problem, which is open.

Results are in `result.md`:

- **Proved:** n = 4, 5, 7 work (25, 121, 5041 are squares). n = 1, 2, 3, 6 fail (2, 3, 7 and 721 are not squares). Also, a solution means n! = (m−1)(m+1).
- **Computed, not proved:** an exact brute-force check over n ≤ 5000 finds no solutions beyond 4, 5, 7.
- **Open:** whether n! + 1 is a square for any n > 7. I found no unconditional proof.
- **Cited, not reproved:** Overholt (1993) shows the abc conjecture would give finiteness, and Berndt and Galway (2000) searched to 10^9. I did not verify either and have marked them as cited.

The write-up is in `result.md` in the problem folder. I did not run Lean. The scratch script was blocked from being written outside the working folder, so I ran the check inline with `python3 -I -c`.