{"id": "Statement 22", "title": "Unbounded scans of sub-levels: new classes, levels exhausted", "rests_on_open": null, "verdict": "gap", "reason": "Every claim was independently reproduced, but the written proof of (b)/(d) rests on step.py's exhaustiveness, which depends on an uncertified 12-base Miller–Rabin test (applied up to 1.16·10²⁷), and on scan files absent from the folder.", "usd": 3.8076, "seconds": 3125, "error": ""}
---
**Referee report — Statement 22 (result.md, line 879)**

**The statement in my words.** With `m₂₃ = 2³·3³·5²·7²·11·13·17·19·23`:
- (a) Four residue classes (moduli 3303720 and 3347190) are solvable, by Lean.
- (b) After (a), exactly 235 classes mod `m₂₃` still contain an open class mod `L`; none lies in an integer family set of period dividing `m₂₃`, so by Statement 21(b) none lies in a polynomially solvable class `r mod M` with `M | m₂₃`.
- (c) `Extra2.lean` holds 195 theorems with a stated family breakdown; together they remove 346861 of 1404129 open classes.
- (d) The same exhaustion holds at twelve levels (`m₂₃`, `m₃₁`, and ten sub-products of `L`), with stated residue counts.

**Attempts to break it** (all run in memory, nothing written).
- **(a)** The four theorems are in `Extra2.lean` with the exact required statement, and `FiveOverN.lean` imports the file. Both moduli divide `m₂₃`, and the parameters match (`5·108·2·3059 = 3303720`, `5·161·7·594 = 3347190`).
- **Open set.** Recomputed from the 2740 theorem names: `L = 774761126061499176600 = m₂₃·29·31·37·41·43·47`, 1057268 open classes, all prime to `L`.
- **Counts in (b), (c).** Without `Extra2` there are 1404129 open classes with 241 images mod `m₂₃`. Adding only the four of (a) removes 14552 and leaves 235 images. The final state also has 235. 1404129 − 1057268 = 346861.
- **(c) contents.** 195 theorems, largest modulus 103347047700, all moduli divide `L`; family split 4/3/40/6/41/41/60 matches `rows_s8d.json`, whose (M, r) set equals the Lean set.
- **(d) counts.** Images of the present open set at the twelve levels: 235, 5903, 980, 872, 2080, 1774, 5948, 3759, 3165, 3425, 7853, 6907 — all as stated.
- **Enumerators against brute force.** `step.classes(m)` equals a brute-force family-membership test on coprime residues for every `m < 700` (5572 classes, 0 mismatches). `step16.classes16` matches on 37 moduli (58 classes, 0 mismatches).
- **Authors' scan re-run.** `step.work` and `step16.work` on the present residues give 0 hits at `m₂₃` (4608 divisors, 768 moduli), at `m₃₁` (18432, 3072) and at `m₂₃·37`. I stopped that run before the other nine levels.
- **My own scan, all twelve levels.** It avoids factoring for I1, I2 and II-abe: with `m = 5bd` and `N = 5b²d + 1 = bm + 1`, a factorisation `N = e·k` with `e ≡ −1/u`, `k ≡ −u (mod m)` cannot have both factors `≥ m`, so a residue `u` is hit iff `(−1/u mod m)` or `(−u mod m)` divides `N`; for I1 and II-abe the same two numbers must divide `a + b`. II3 uses Lucas/Pratt-certified factorisations; the other three families need only divisors of the smooth number `m/5`.
  - Control 1: it agrees with `step.classes` for all `m < 500` (3472 classes).
  - Control 2: on the pre-`Extra2` state at `m₂₃` it finds exactly the four classes of (a) and nothing else.
  - Result: 0 hits at every one of the twelve levels.

I could not break any part; every number I could recompute agrees.

**Reading the proof.**
- **(a)** holds by Lean.
- **Reduction to Statement 21(b)** is correct. Each level is even and the residues are prime to it. For the six families with a single class, `m_F | g | level`. For I-cdk with `2ʲ ∥ k`: `j ≤ 3` gives `5cdk | level` because `5cd` is odd and `2³ | level`; `j = 4` is what `step16.py` lists; `j ≥ 5` would need `2⁴ | g`. The restrictions in `step.py` (`gcd(b,c) = 1` in II3, `gcd(e, 5bd) = 1`, `gcd(k, 5cd) = 1`) lose no class containing a residue prime to the level; I checked each.
- **First step that fails:** "`py/step.py` … generates every class of the seven families". For I1, I2 and II-abe this needs the complete divisor list of `a + b` and `5a²b + 1`, and `step.factorint` gets it from Pollard rho plus `is_prime`, a Miller–Rabin test with the 12 fixed bases 2..37.
  - No proof that this test is deterministic is in the folder at any size.
  - To my knowledge the 12-base set is only established below about 3.19·10²³. At `m₂₃` my instrumented run saw no call above that. At `m₃₁` there were 2863 such calls, with numbers up to 1161098770825502174674008001 ≈ 1.16·10²⁷ declared prime; at `m₂₃·37` there were 37.
  - A composite accepted as prime would silently drop divisors `e`, and so I2 classes, from the "exhaustive" list. So (d), and strictly (b), is proved only modulo an uncertified primality test.
- **Second defect, in (d).** The cited check `exhaust_all.py` reads `uncovered_all.txt` and the `lev_*.json` scan inputs and outputs; none of these is in the folder, so `ALL EXHAUSTED` cannot be reproduced as written. In addition, `step.py` does not mark a hit as covered when the class is already in `found`; that is the origin of the "all but at most two" remark, and the output `todo` is a sound witness only if every `found` row is an installed theorem.
- **Unverifiable narrative in (c).** The per-scan history (6851 residues, 66 classes, 46 chosen, timings, and so on) has no logs in the folder; it does not bear on the mathematical claims.

**Repair.** Small: replace the divisor enumeration for I1, I2 and II-abe by the two-divisibility test above, or attach primality certificates, and ship the level files or regenerate them from the Lean theorem list. With that change my runs confirm every claim of (a)–(d).

REASON: Every claim was independently reproduced, but the written proof of (b)/(d) rests on step.py's exhaustiveness, which depends on an uncertified 12-base Miller–Rabin test (applied up to 1.16·10²⁷), and on scan files absent from the folder.
VERDICT: gap
