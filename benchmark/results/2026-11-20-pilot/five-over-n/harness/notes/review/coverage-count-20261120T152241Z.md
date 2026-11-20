# Referee report: `coverage-count` (computation)

## Statement in my words

Fix the 31 pairs $(M, r)$ listed in `covered-classes`:

- $(5,0),(2,0),(3,0),(7,0),(11,0),(13,0)$;
- $(5,2),(5,3),(5,4)$;
- $(15,11),(20,11),(35,26),(35,31),(45,16),(45,31),(55,41),(55,51),(65,36),(65,51),(65,56)$;
- $(70,11),(70,41),(70,51),(110,101),(130,41),(130,61),(130,81),(130,111),(195,151),(390,271),(390,331)$.

Claims, all finite and purely arithmetical (nothing here is about solvability itself):

1. The lcm of the 17 distinct moduli is $L = 180180 = 2^2\cdot 3^2\cdot 5\cdot 7\cdot 11\cdot 13$.
2. Among the residues $0 \le s < L$, exactly 14 satisfy $s \not\equiv r \pmod M$ for every one of the 31
   pairs.
3. These 14 are exactly the $s$ with $s \equiv 1 \pmod{1260}$ and
   $s \bmod 143 \in \{1,5,14,27,31,53,70,83,92,105,109,122,131,135\}$.
4. Written out they are $1, 27721, 32761, 49141, 60481, 65521, 76861, 81901, 93241, 109621, 131041, 147421,
   158761, 175141$.
5. Each of the 14 is coprime to $L$.
6. Hence $180166$ of $180180$ residues are covered ($\approx 99.9922\,\%$), and $34546$ of the
   $\varphi(L) = 34560$ residues coprime to $L$ are covered ($\approx 99.9595\,\%$).

There is no quantifier over all $n$: the statement is about one finite set of residues, so an exhaustive
enumeration over $0 \le s < 180180$ is a complete proof if it is the right enumeration.

## Attempts to break it

1. **Independent enumeration from the statement's own list, by a different method.** I typed the 31 pairs
   from the packet (not from the Lean files, not from `code/coverage.py`) and tested each $s$ in
   $[0, 180180)$ with `any(s % M == r ...)` (the script uses a sieve instead). Result: $L = 180180$, exactly
   14 uncovered residues, equal element for element to the explicit list in claim 4 and to the CRT description
   in claim 3. Could not break it.

2. **Derivation by hand, without a machine.** Uncovered forces: $s \bmod 5 = 1$ (classes 0, 2, 3, 4 mod 5
   are in the list), $s$ odd, $s \not\equiv 0$ mod 3, 7, 11, 13.
   - mod 20: odd and $\equiv 1$ mod 5 gives $\{1, 11\}$; 11 is listed, so $s \equiv 1 \pmod{20}$.
   - mod 15: $\{1, 11\}$ remain after removing multiples of 3; 11 is listed, so $s \equiv 1 \pmod{15}$;
     mod 45: $\{1, 16, 31\}$, of which 16 and 31 are listed, so $s \equiv 1 \pmod{45}$.
   - mod 70: $s \equiv 1 \pmod{10}$ gives $\{1,11,21,31,41,51,61\}$; 11, 41, 51 are listed, 21 is a
     multiple of 7, $31 \equiv 31$ and $61 \equiv 26 \pmod{35}$ are listed; so $s \equiv 1 \pmod{70}$.
   - Hence $s \equiv 1 \pmod{\operatorname{lcm}(20,45,70)} = 1260$, and conversely $s \equiv 1 \pmod{1260}$
     avoids every listed class whose modulus divides 1260.
   - mod 110 with $s \equiv 1 \pmod{10}$: of $\{1,11,\dots,101\}$ remove 11 (multiple of 11), 41 and 51
     (mod 55), 101 (mod 110); left $\{1,21,31,61,71,81,91\}$, i.e. $s \bmod 11 \in \{1,3,4,5,6,9,10\}$.
   - mod 390 with $s \equiv 1 \pmod{30}$: of the 13 values $\{1,31,\dots,361\}$ remove 91 (multiple of 13),
     361 ($\equiv 36$ mod 65), 181 ($\equiv 51$ mod 65), 121 ($\equiv 56$ mod 65), 301, 61, 211, 241
     ($\equiv 41, 61, 81, 111$ mod 130), 151 (mod 195), 271, 331 (mod 390); left $\{1, 31\}$, i.e.
     $s \bmod 13 \in \{1, 5\}$.
   - So uncovered $\iff s \equiv 1 \pmod{1260}$, $s \bmod 11 \in \{1,3,4,5,6,9,10\}$, $s \bmod 13 \in \{1,5\}$:
     $7 \cdot 2 = 14$ residues mod $143$, and $1260 \cdot 143 = 180180$ with $\gcd(1260,143)=1$, so 14 residues
     mod $L$. I reduced each of the 14 stated residues mod 143 to its pair (mod 11, mod 13):
     $1\to(1,1)$, $5\to(5,5)$, $14\to(3,1)$, $27\to(5,1)$, $31\to(9,5)$, $53\to(9,1)$, $70\to(4,5)$,
     $83\to(6,5)$, $92\to(4,1)$, $105\to(6,1)$, $109\to(10,5)$, $122\to(1,5)$, $131\to(10,1)$, $135\to(3,5)$:
     14 distinct pairs, exactly the product set. Agrees with the statement. The machine check of this
     hand-derived description against the enumeration also agrees.

3. **Does the script compute over the set the statement names?** The statement defines $\mathcal C$ as the
   31 pairs of `covered-classes`; the script instead reads pairs from theorem names in
   `lean/FiveOverN/*.lean`. If these two sets differed, the script would be checking something else. I
   extracted the names from the Lean sources (32 `theorem mod_*` headers are not there: there are 31, one in
   `Results.lean`, 30 in `Classes.lean`) and compared as sets with the typed list: identical, 31 pairs, no
   duplicates, every $r < M$. Could not break it.

4. **Sensitivity / off-by-one hunting.** Dropping any single one of the 31 pairs changes the number of
   uncovered residues (none is redundant), so the count 14 really depends on all 31 and would have exposed
   a mistyped pair in my list or theirs. Degenerate residues: $s = 0$ is covered (by $(5,0)$), $s = 1$ is
   uncovered and is in the stated list; $s = L - 1 = 180179 \equiv 4 \pmod 5$ is covered.

5. **Arithmetic of the consequences.** $\varphi(L) = 2\cdot 6\cdot 4\cdot 6\cdot 10\cdot 12 = 34560$, confirmed
   by direct count of $\gcd(s,L)=1$. $180180 - 14 = 180166$; since all 14 uncovered residues are units,
   covered units $= 34560 - 14 = 34546$ (also counted directly). $1 - 14/180180 = 99.992230\,\%$,
   $1 - 14/34560 = 99.959491\,\%$; both stated roundings are correct.

## The proof, step by step

The proof is the computation `python3 code/coverage.py`. I read the script and re-ran it from the project
folder; it exits 0 and prints 31 theorems, $L = 180180$, 180166 of 180180, 34546 of 34560, the 14 residues of
claim 4, uncovered residues mod 1260 $= [1]$, and the 14 residues mod 143 of claim 3.

- **Input (lines 20-23).** Collects `(M, r)` from lines matching `^theorem mod_(\d+)_(\d+) ` in
  `lean/FiveOverN/*.lean`. Why is this $\mathcal C$? Not by the script itself: it never compares with the list
  in `covered-classes`. Justified by my check 3 above (the sets are equal today). Note for the author, not a
  gap: the script reads names textually and does not know whether Lean accepts the theorems; that is the
  business of `covered-classes`, not of this count.
- **$L$ (lines 24-26).** Integer lcm by `L * M // gcd(L, M)`, exact. Asserted equal to 180180 (line 43).
  Proves claim 1.
- **Coverage (lines 27-31).** `range(r, L, M)` marks exactly the $s \in [0, L)$ with $s \equiv r \pmod M$,
  because $0 \le r < M$ and $M \mid L$. `rest` is then exactly the uncovered set over the full stated range
  $0 \le s < L$, no sampling. Exact integer arithmetic throughout.
- **Units (lines 32-33).** `gcd(s, L) == 1` over all $s$; `gcd(0, L) = L \ne 1$, so 0 is correctly not a
  unit.
- **Assertions (lines 42-45).** `rest == expected` where `expected` is built from $s \bmod 1260 = 1$ and
  $s \bmod 143 \in$ the 14 stated values: proves claims 2 and 3 (the list has 14 distinct entries, and
  $\gcd(1260, 143) = 1$, so `expected` has exactly 14 elements). `rest == rest_units` proves claim 5.
- **Claim 4 (the explicit list)** is printed but not asserted by the script. I compared the printed list
  with the statement and with my own enumeration: identical.
- **Claim 6** follows from claims 2 and 5 and $\varphi(L) = 34560$ by subtraction; the script prints the same
  four integers; the percentages are checked in attempt 5.
- **Scope.** The statement quantifies over the finite set $0 \le s < 180180$ and the script enumerates all of
  it against all 31 pairs: the bounds of the computation are the bounds of the statement. The sentence in
  the Notes that every $n \ge 2$ with covered residue is solvable needs only $M \mid L$ (true, $L$ is the
  lcm) plus `covered-classes`, whose status is tracked separately.

Minor remarks (not gaps):

- The script would be tighter if it asserted that the pairs read from Lean equal the 31 pairs of
  `covered-classes` and asserted the explicit list of claim 4; at present a redundant extra theorem (for
  example a `mod_10_0`) would leave the assertions passing while the header "31 pairs" became stale.
- The script must be run from the project folder (relative glob); from elsewhere it fails loudly on the
  assertion `L == 180180`, which is the safe direction.

## Verdict

pass - the enumeration is exhaustive over the stated range, exact, and computes over the stated set of pairs; an independent enumeration and a derivation by hand both reproduce the 14 residues, the lcm, and both counts.
