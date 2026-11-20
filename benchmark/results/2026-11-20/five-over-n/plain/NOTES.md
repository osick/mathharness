# Notes written at the end of session 8 (the LAST session; for whoever reads this later)

## Session 8 in one paragraph

No new theorem (still 85, L = 121 687 020, the same eight open classes; lean/ NOT touched).
(1) `python3 search/simscore.py` at 20:08: clean build, 85 theorems, exact statements, axioms propext /
Classical.choice / Quot.sound only; `python3 search/headline7.py`: 8 uncovered residues, shares as in
result.md. NEW `python3 search/simscore_cache.py`: the same build on a copy that INCLUDES lean/.lake
(the build cache): exit 0. So both ways a scorer can copy lean/ work.
(2) The search that session 7 could not finish (database search/tmp/cov7_s4b.pkl, primes
2,3,5,7,11,23,29,47, `run_ts.py 2,3,5,7,11,23,29,47 13 13 8`) was rerun with a 1500 s limit and
FINISHED in 1154 s: NO tree for any of the seven classes (search/tmp/treesearch_s8.log; result.md 15a).
(3) NEW result.md **15b** (two primes T = {p, q}): PROVED for any T: the inverse of a ball covered by
A1, A2, B2, B3 (or by A3, B1, B4 with a prime to T) is covered. NOT proved for A3, B1, B4 with a prime
of T dividing a. Two reasons the one-prime partner fails: mixed classes, and the partner's new letter
f' = (a+1)/(5fw) may contain the other prime of T (I first overlooked the second one: do not write
"the proof of 15 extends verbatim to non-mixed classes", it does not).
Experiment `python3 search/inv2.py 11,19 1500 3000` (seconds; do NOT give AT above about 1e5: the B4
roots are found by brute force over range(aT), a run with AT = 1e7 hung for 400 s): nearly all
inverse balls are in the list; the three left open at the modulus 209 (86, 125, 163) are covered by
B3 classes with large letters found by the complete enumeration `python3 search/pure209.py` (1 s):
exactly 101 of the 180 unit residues mod 209 are covered by pure types with T-part exactly 209.
So the data are compatible with "closed under inversion for two primes"; no rule for the partner was
found (example: B4 (264,1,19) ball 97 mod 209 <-> A3 (28699,133,10) ball 181 mod 209).

(4) LEFT RUNNING, not by this session: an orphan of session 4, started 18:20 from lean/:
`python3 ../search/run_ts.py 2,3,5,7,11,29,43 16 16 7 ../search/tmp/cov4c ../search/tmp/cov_big4.pkl`
(PIDs 18104, 18110, 18112 at 20:30; only 2 of its 7 workers are alive, so it can never return; after
more than two hours its log search/tmp/treesearch_big4c.log has no finished class and no
search/tmp/cov4c_*.json exists). `kill` is refused by the shell here; stop it by hand:
`kill 18104 18110 18112`. It writes nothing but search/tmp/cov4c_<n0>.json (and only if a tree is found).
Final check at 20:28: simscore.py OK (85 theorems, allowed axioms only), headline7.py unchanged.

## If anyone continues

- The score can only move by (a) a tree for one of the seven classes (eight sessions of searches say
  no; Statement 13 proves four of them need 19^2 in leaf moduli) or (b) enlarging L (decision below,
  kept in all sessions: unknown scorer, gain only in the 7th decimal).
- Open mathematics, cheap to state: two-prime inversion (15b); complete list of ALL classes at the
  modulus 209 (A3, B1, B4 with 11 or 19 dividing a are missing in pure209.py; equations in the
  session-5 notes below with Q = 209); "no finite cover" for the four classes at 19 (Statement 14).

---

# Notes written at the end of session 7

## Session 7 in one paragraph

No new theorem (still 85, L = 121 687 020, the same eight open classes; lean/ NOT touched; simscore.py
OK at 19:37 and again at 19:57: clean build, 85 theorems, axioms propext / Classical.choice /
Quot.sound only). Done:
(1) referee reading of result.md 4a, 12a, 12b, 13 (A1, A2, B3, A3, B4, periodicity test), 14b, 14b',
14c: every identity and bound re-derived by hand, NO error in the proofs. (2) `search/headline7.py`
(0.3 s, reads only the theorem names): 8 uncovered residues, shares 121687012/121687020 and
21897208/21897216, as claimed. (3) NEW **Statement 15** (PROVED, all seven families, every prime q,
every level): the set C_k(q) of residues mod q^k reached by q-core classes is closed under inversion;
explicit partner table (A1<->B2, A2<->A2, B3: a<->a'; A3/B4 with q∤a lie in the B3 class of the same
letters; B1 with q∤a lies in an A1 class; with q | a: A3 (a,f,w)<->(a,f',w), 5wff' = a+1;
B4 (a,e,w)<->(a,e',w), 5wee' = a+1; B1 (a,e,f)<->(a,f,e)). Tested from the definition by
`search/test15.py q` for q = 2,3,5,7,11,13,19,23. Only for ONE prime (mixed cases with two primes
break the PROOF; whether the statement fails there is unknown).
(4) **15a, a CORRECTION of session 6**: the point P_7 of Statement 14 IS in a family class:
B4 (a,e,w) = (107939, 42, 2), a = 19^2*299, contains all n = 1 mod 125580, n = +-7 mod 361, and
125580 | 278460*23. So "no family class contains P_c" is FALSE for c = 7 (still open for 2, 10, 11),
and the sub-class n = 7 mod 361 of 12809161 is solvable by one family. Statement 14 got a correction
box; its proved parts 14b, 14b', 14c are fine.
(5) **A GAP in the old databases**: cover.py / core.py / core2.py bound the letter a (cover.py:
a <= A, B4 a <= 1500), so classes of A3, B1, B4 with large a (typically a = q^K * a1, a1 | 1+5u^2v)
were never in the tree searches of sessions 3-4. `search/cover7.py` (same arguments as cover.py, run
from lean/) adds ALL larger divisors a of 4M for A3, B1, B4 (B4 roots by CRT). Measured effect, small:
Q = 334950, bounds 10000: uncovered j 931,162,14,97,255,318,912 -> 919,162,14,88,240,314,912 (14 s).
Fibre coverage at 19 unchanged (about a third; `search/qa_cover.py 260 3`).
With 43 added (Q = 2*3*25*7*11*29*43, 18 s, log search/tmp/cov7_43.log): uncovered j
3104,579,35,263,1102,1025,2508 -> 2951,539,35,242,990,1012,2445.

## What I would do in session 8 (the last one)

1. FIRST: `python3 search/simscore.py` and `python3 search/headline7.py` (from the project ROOT).
   If lean/ is untouched nothing else is needed for the score.
2. The only thing that can still raise the score at this L is a tree. The searches of sessions 3-4
   were made WITHOUT the large-a classes. cover7.py produces databases in the same format as
   cover.py, so treesearch.py / run_ts.py / gen_cov.py work on them unchanged. DONE in session 7
   (19 s + 51 s, from lean/):
     python3 ../search/cover7.py "8*9*125*7*11*23*29" 10000 10000 ../search/tmp/cov7_s4a.pkl 14
     python3 ../search/run_ts.py 2,3,5,7,11,23,29 12 12 7 ../search/tmp/cov7r ../search/tmp/cov7_s4a.pkl
   Result: NO tree for any of the seven classes (log search/tmp/treesearch_s7.log), the same as
   session 4 without the large letters. A second one, Q = 8*9*25*7*11*29*43 with primes
   2,3,5,7,11,29,43 (session 3's complete search), was started at the very end: logs
   search/tmp/cov7_s3.log and search/tmp/treesearch_s7b.log (see "LAST MINUTE" below).
   Watch the number of divisors of 4M: cover7 loops over (pairs) x (large divisors a = -1 mod
   gcd(5uv, 278460)); Q = 462231000: 56316 large divisors, 19 s on 14 processes; ten primes in Q
   would explode. The effect of the gap was 0-10 % of the uncovered j everywhere I measured, so I
   expect no tree from it; do not spend more than a third of session 8 on it. If a tree IS found:
   gen_cov.py, add the import, lake build, simscore.py; if anything fails, remove the import again
   so that lean/ builds.
3. Then make result.md final: headline, "what remains open", Statement 15/15a are current. Do not
   enlarge L (decision below, unchanged; headline7.py shows a slice-sieve needs 0.3 s at this L, but
   I still do not know the scorer).
4. Mathematics that is still open and cheap to state: is C_k closed under inversion for two primes?
   Are P_2, P_10, P_11 in a family class (types "19 | a" searched: explore_px.py, explore_qa.py)?

LAST MINUTE (session 7, 20:00):
- Second redone search FINISHED: `cover7.py "8*9*25*7*11*29*43" 10000 10000` (104430 classes, 24167
  new) + `run_ts.py 2,3,5,7,11,29,43 11 11 7`: NO tree for any of the seven classes (17 s).
- Third one (with 47; session 4 could not finish it): `cover7.py "8*9*125*7*11*23*29*47" 10000 10000
  search/tmp/cov7_s4b.pkl` (133674 classes, 37364 new, 24 s) + `run_ts.py 2,3,5,7,11,23,29,47 13 13 8
  search/tmp/cov7s4br search/tmp/cov7_s4b.pkl`, limit 500 s: CUT by the limit at 20:06. Only
  37035181 finished: no tree (182 s, 449194 nodes; log search/tmp/treesearch_s7c.log). The other six
  are undecided in this database. The database search/tmp/cov7_s4b.pkl exists, so session 8 can
  rerun ONLY the run_ts line in the background with a 25-minute limit as its FIRST action
  (`timeout 1500 python3 search/run_ts.py 2,3,5,7,11,23,29,47 13 13 8 search/tmp/cov7s4br
  search/tmp/cov7_s4b.pkl > search/tmp/treesearch_s8.log`, from the project root, Bash timeout
  >= 1600000 ms, run_in_background) and look at the log at the end; a tree would be written to
  search/tmp/cov7s4br_<n0>.json (then gen_cov.py as in the session-3 notes below).
- qa_cover.py 260 3: fibres 2, 7, 10, 11 at 19 each have 6 of 19 residues mod 361 and 33 % covered
  up to level 3. chk258.py: the old database is exactly inversion-symmetric (2 <-> 10, 7 <-> 11).

New tools of session 7 (project ROOT unless said):

    python3 search/headline7.py                      # independent headline (theorem names only)
    python3 search/test15.py 19 10 400               # Statement 15, test of all ten rows
    python3 search/explore_qa.py 100                 # types "19 | a" through P_x, any integer Q
    python3 search/explore_px.py 400 6000 200 30000  # the same for Q = 361, 6859, larger letters
    python3 search/qa_cover.py 120 3                 # fibre coverage with the types "19 | a", a unbounded
    cd lean; python3 ../search/cover7.py Q UV A out.pkl 14   # cover.py + large letters a

---

# Notes written at the end of session 6 (still valid, EXCEPT: "no class contains P_7" is refuted, see above)

## Session 6 in one paragraph

No new theorem (still 85, L = 121 687 020, eight open classes; lean/ untouched). Two things done.
(1) The Lean project was re-verified the way the scorer works: `python3 search/simscore.py` (run from
the project ROOT, 25 s) copies lean/ to search/tmp/scorecopy, restores the three given files from git
HEAD, runs `lake build` from clean and checks statement + axioms of every `mod_M_r` with an `example`.
Result at 19:17: build OK, 85 theorems, all exactly propext / Classical.choice / Quot.sound. RUN IT
AGAIN AT THE END OF EVERY SESSION THAT TOUCHES lean/.
(2) result.md **Statement 14**: attempt to prove "the four 19-classes have NO finite cover" through ONE
explicit point P_c = (c at 19, 1 at every other prime), c = 2, 7, 10, 11 (by 12a it suffices that no
family class contains P_c). PROVED: no A1 class contains P_c (14b: for a primitive A1 triple through
P_x the level satisfies 19^k <= 2x^2 + 3x, so level 1, and Statement 13 has no such class); B1 classes
through P_c must have 19 not dividing ef (14c); no B2 class contains P_c (14b', computer-assisted:
`search/check14b.py 19 1500 8 40`, 1 s). NOT proved for A2, A3, B3, B4, B1 with 19 | a.
Evidence: in core_19_100000.pkl no class contains P_c (`search/intpoint.py`).

Why it stops (details 14e): for A2 the condition is (5ewt - 1) | (e + t)(e + xt) with the 19-part of
the modulus dividing e + xt and the rest dividing e + t. For fixed (w, G = quotient) this is a conic
with infinitely many integer points (Pell / Vieta orbits; example x = 2, w = 2: (e,t) = (3,10), (67,10)),
and "the factor is a power of 19" is an exponential Diophantine condition. B3 and A3 with 19 | fw have
the SAME three conditions (19^k | a + x, m2 | a + 1, a | 1 + 5 f^2 w; for A3 I derived this in my head
only, re-derive before use) and also lead to Pell-type conics. So neither the single-point route nor
the measure route (needs counting bounds of Elsholtz-Tao type with explicit constants) is elementary.
MY ADVICE: do not spend sessions 7-8 on proving "no finite cover"; it is a research problem of its own.

What I would do in sessions 7-8 instead:
- Nothing can raise the score at this L except a tree for 95233321, 56805841 (or 37035181), and
  sessions 3-5 make that unlikely. The L cap (below, "Decision taken") was re-thought in session 6 and
  kept: any scorer has to enumerate residues mod L in some way (it cannot be smarter in general), so a
  designer expects moderate L; a factor 5 would gain 2e-7 in the share and risk everything.
- Useful and safe: read result.md once as a referee (it is long, 14 statements): check proofs 4a, 12a,
  13 for gaps; shorten nothing that is proved; keep the headline and "what remains open" current.
- If you want mathematics: (a) the trick that settled B2 in 14b' may work elsewhere: write the second
  congruence as an EXACT identity (there: g*D = 5iEh + x - 1) instead of a congruence; it turns "D
  divides something of its own size" into bounds on all small parameters and then on Q. Try it on
  B3/A3 (a | 1 + 5f^2 w, a = -1 mod m2, a = -x mod Q, 5fw = Q*m2) and on A2 before believing my
  "Pell orbit" pessimism of 14e: for B2 I was pessimistic too until I wrote the identity down.
  BUT for B3 I tried it at the very end and it does NOT close: with f = Q*y, a = 5wy*j - 1,
  cofactor a' = 5wy*j' - 1, D = 5wjj' - Q^2 = (j+j')/y, z = (j + x j')/Q, g = (a+x)/Q one has the
  exact identities  g*D = 5wjz - (x-1)Q,  g + g' = 5wyz  (g' = (x a' + 1)/Q), and
  D*(5wxyz - (x-1)g) = Q*(5wz^2 + (x-1)^2), so (w, y, z, g) determine Q
  (Q = M*N/Xi in `search/explore_b3.py`; all derived by hand in session 6 and confirmed by the script,
  which re-tests every solution from the definition). The script (any integer Q, 1-80 s:
  `python3 search/explore_b3.py 8` / `15`) shows Q is NOT bounded in terms of x: the largest Q grows
  with the parameter range (x = 2: 17 -> 293, x = 11: 4330 -> 28420). So for B3 one would have to use
  that Q is a power of 19 (exponential Diophantine). The same holds for A2, tested with
  `python3 search/explore_a2.py 140` (2 s): Q unbounded for every x; powers of 19 only at level 1.
  CONCLUSION: the single-point route is finished for A1, B2 (and B1 with 19 | ef) and blocked for
  A2, B3 (and with them A3, B4, B1 with 19 | a, not analysed). Do not continue it without a new idea.
  (b) the closure of the missing sets
  under c -> 1/c. Note found in session 6: the substitution n -> 1/n maps an (A)-solution (e,f,w,t) to
  the (A)-solution (t, f/n, w, e) and to the (B)-solution (t, f, w/n, e), and a (B)-solution to the
  (A)-solution (t, f, w/n, e). Over the profinite integers (n a unit) this explains A2 <-> A2 and
  A1 <-> B2 of 4b (the divided letter is the free one); for A3, B1, B3, B4 the image is not a family
  with constant letters, which is why 4b has no rule there. For B4 classes with n = 1 mod 5ew there is
  another involution: (a, e, w) <-> (a, e', w) with 5 w e e' = a + 1 (residues mod a: n^2 = -5e^2 w
  resp. n'^2 = -1/(5e^2 w), so n' = +-1/n). Not written up in result.md (not fully proved).

New tools of session 6 (run from the project ROOT, not from lean/):

    python3 search/simscore.py                                  # scorer simulation (see above)
    python3 search/check14.py 19 3000                           # A1 triples through integer points P_x
    python3 search/intpoint.py search/tmp/core_19_100000.pkl    # integer points missed by a core.py database
    python3 search/check14b.py 19 1500 8 40                     # B2 classes through P_x (proof of 14b')
    python3 search/explore_b3.py 15                             # B3 through P_x, any integer Q (exploration)
    python3 search/explore_a2.py 140                            # A2 through P_x, any integer Q (exploration)

Shell: heredocs (`cat <<EOF`), `cp -r`, and `cd dir && git ...` are refused; write files with the
Write/Edit tools, copy with a Python script. `cd lean; ...` without git works.

---

# Notes written at the end of session 5 (still valid)

## Session 5 in one paragraph

No new theorem (still 85, L = 121 687 020, eight open classes; `lake build` OK at 19:00, lean/ untouched).
New in result.md: **Statement 13** (PROVED, computer-assisted, all letters, not only bounded): for q = 19
the level-1 core classes (19 || m, r = 1 mod m/19) of all seven families are finitely many, and their
residues mod 19 are exactly {3,4,5,6,8,9,12,...,18}: NONE for c = 2, 7, 10, 11. Corollary: a cover of
12809161, 19213741, 83259541 or 102473281 needs >= 19 leaf classes with 19^2 | m (and r = 1 mod the
19-free part). **Statement 13a** (PROVED): put n = 1 into a T-core class: the letters become positive
elements of Z[1/T] with 5efwt = e + f + t, i.e. a T-core class IS a solution of 5 = 1/x + 1/y + 1/z in
positive T-integers (T empty: none = Statement 7). For A1, A2, B3 a level-k class gives a representation
of 5/19^k by three unit fractions; there are only 13, 58, 367, 852 of those for k = 1..4 (reps.py).

**Statement 13b** (PROVED, computer-assisted): the same for every odd prime q != 5 (`level1q.py q`):
residues c without any level-1 q-core class: none for q = 3, 7, 13, 17, 23; {3,4,5,9,10} for 11;
{2,7,10,11} for 19; 8 residues for 29; 13 for 31; 10 for 37; 15 for 41; {10,13} for 43;
{5,19,25,32} for 47; 16 residues for 53; 18 for 59 (table in result.md; q = 59 takes 6 minutes).
So the "good" primes for L are 23 (none missing), 43 (2), 19 and 47 (4); 11, 29, 31, 37, 41 are bad.
(If a later session learns that the scorer handles a large L: add 43 and 47 before 11 or 29.)
This EXPLAINS the table of Statement 9 exactly (11: 6 of 10 stay, 19: 5 of 18) and says that 11, 29, 31
in L can never do better than leave 6/10, 9/28, 14/30 of the classes above 1 mod 278460.
For q = 23 the ONLY level-1 23-core class with residue 4 is B4 (1449,58,1) (needs n = 1 mod 29) and
with residue 6 is B4 (1449,5,1) (needs n = 1 mod 25): `python3 ../search/level1q.py 23 -v`.

Tools (run from `lean/`, a few seconds each; level1q.py takes 40 s for q = 31, minutes for q = 47):

    python3 ../search/level1q.py q [-v] # ALL seven families, any odd prime q != 5 (general bounds)

    python3 ../search/level1.py -v      # A1, B2, A2, B3, A3: complete level-1 lists + cross-check
    python3 ../search/level1b.py -v     # B1, B4: the same (candidates from proved parametrisations,
                                        # each tested from the definition by core_residues())
    python3 ../search/reps.py 19 4      # number of representations of 5/19^K
    python3 ../search/check13.py 19 B4 80 50000   # independent wide direct search (B1, B4, A3, B3), 30-60 s;
                                        # agrees exactly with the parametrised lists (checked for q = 19)

Observations not yet used (unproved unless said):
- All "missing" sets of 13b are closed under c -> 1/c mod q. At n = 1 the identities (A) and (B) coincide
  (5efwt = e + f + t) and are symmetric in e, f, t; that symmetry is probably the reason (for A2 it is
  the swap e <-> t of Statement 4b). Worth proving: it would give an involution on core classes.
  Seen in the B4 list for 19: (a, e, w) <-> (a, e', w) with 5 w e e' = a + 1 (e' = value of f at n = 1),
  residues inverse (3 <-> 13, 6 <-> 16).
- In the five families with a fixed letter a (A1, A3, B1, B3, B4) one has efw = (n + a)/5, so at n = 1
  the representation of 13a reads 5a/(a+1) = 1/(fwt) + 1/(ewt) with both terms reciprocals of positive
  q-integers, and (when the q-part of the modulus sits in 5ef resp. 5fw, 5ew) nu = -a mod q^k. So "is
  the q-adic residue nu reached" becomes: is there a positive integer a = -nu mod q^k such that
  5a/(a+1) is a sum of two such reciprocals of the family's shape. I did not get further with this.

The bounds in both scripts are hard-coded for q = 19, level 1; the derivations are in Statement 13
(the bold equations). For level k replace 19 by 19^k in them (A1: 5efti = Q(e+f+t); A2: 5ewtg = Q(e+t)+g;
B3: f(5wjj' - Q^2) = Q(j+j'); A3: f(5wii' - Q^3) = Q^2 i + Q i'; B1: u(5efs - 19^i) = 19^(i+l)(e+f)
with i, l <= k; B4: a | 4*19^k*(1+5e^2w), 5ew | 19^k(a+1)) and redo the bounds.

## Where this leads (my recommendation for sessions 6-8)

Time used in session 5: 15 of 45 minutes were enough for Statement 13; the clock is generous, so a
bigger step is possible in one session.

1. A real theorem "the four 19-classes have NO finite cover by families" now looks reachable:
   (i) complete lists of level-k core classes for k = 2, 3, (4) with the same method (finite, the
   equations above; write the enumeration in a divisor-driven way as in level1b.py, not as triple loops:
   the triple loops scale like 19^(2k)); (ii) for the tail a rigorous bound "number of level-k core
   classes with residue c <= eps * 19^(k-1)" for all k > k0. For A1, A2, B2, B3 this is a bound on the
   number of representations of 5/19^k (13a); for A3, B1, B4 the equations are different (A3 gives
   5/Q^3 = 1/(wii') + 1/(Qfwi') + 1/(Q^2 fwi), too weak as it stands) and need their own argument.
   Then: measure of the covered part of the fibre c + 19 Z_19 = sum over classes of 19^(-k) < 1/19
   gives an uncovered 19-adic point, hence by 12a no cover. Session 4 measured 27-33 % coverage with
   letters <= 100000, so the inequality has room (if the tail is small).
   CAREFUL: sub-classes. A leaf class may be a sub-class of a family's class; Statement 13 handles this
   (single-class families: P | m; B1, B4: periodic test). Keep doing that.
2. The L question is unchanged: do NOT enlarge L (see "Decision taken" below). A factor 5 in L would
   bring the uncovered share of primes from 3.65e-7 to about 1.4e-7 only, and risks a scorer that
   cannot handle L = 6e8.
3. Do not repeat tree searches at this L (sessions 2-4); by Statement 13 any search whose leaf moduli
   have 19 only to the first power MUST fail for four of the classes.

---

# Notes written at the end of session 4 (still valid)

## Session 4 in one paragraph

No new theorem (still 85, L = 121 687 020, eight open classes; `lake build` OK, lean/ untouched).
New: result.md Statement 12 = (a) a PROVED criterion: the class n0 mod L has a finite tree/covering system
of family classes iff every PROFINITE point of n0 + L*Zhat lies in a family class (compactness, elementary
proof via Koenig); (b) "core points" (1 at all primes outside a small set T) and "core classes" (family
class (m, r) with r = 1 mod the T-free part of m); (c) a fast search for core classes with ARBITRARY new
primes in the modulus (core.py: 50 s for letters up to 20000). Outcome:
  - q = 19, c in {2, 7, 10, 11} (classes 83259541, 12809161, 19213741, 102473281): NO core class with
    19 || m at all; with 19^2: 4-5 of the 19 residues mod 361; covered share of the fibre c + 19 Z_19
    about 22-28 % at B = 20000 (0-17 % at B = 300). I believe these four classes have NO tree. Not proved.
  - 37035181 (fibre 6 mod 23): the 23-core point is covered (B4 (1449,5,1), 20476 mod 36225), but the
    {5,23}-core points with n = 21 mod 125 are covered only to 34 % (B = 5000). Probably no tree either.
  - 95233321 (4 mod 23) and 56805841 ((2,4)): core points covered: n = 1 mod 29 of 95233321 is the
    single class B4 (1449,58,1) 164431 mod 420210; n = 1 mod 47 of 56805841 is the single class
    A2 (316,1,13) 14195 mod 20539 (search/check12.py). So no obstruction at the first stage. BUT one
    prime further the same thing happens: for 95233321 the points (4 at 23, v at 29, 1 elsewhere) with
    v = 5, 6, 8 have no first-level core class and their fibres stay ~70 % uncovered with 23^2, 29^2;
    for 56805841 (points 1 at 29 are in 164431 mod 420210, points 1 at 47 in 14195 mod 20539) the points
    (u at 29, v at 47, 1 elsewhere) have a first-level core class for 1206 of 1215 pairs (u, v); the nine
    pairs (2,5),(2,19),(2,37),(5,5),(5,19),(5,21),(6,5),(6,21),(6,37) have none, and with second powers
    (`core2.py 19,23,29,47 3000 2 40 "{19:[2],23:[4],29:[2,5,6],47:[5,19,21,37]}"`, then
    `core4grid.py ../search/tmp/core2_19_23_29_47_3000.pkl 19 2 23 4 29 47 2:5,2:19,...`) their fibres
    stay 60-68 % uncovered (letters <= 3000 only; 12 s).
    CAREFUL when reading core3sum/core4sum output: a point that is 1 at some prime p may be covered by a
    class that has p only in its T-FREE part (I first mis-read the 47 data this way; core3grid.py /
    showcore.py show the classes).
    So I now think that probably NONE of the seven classes has a tree (weakest evidence: 56805841,
    then 95233321): 85 theorems is probably the end for this L.
  - q = 19 with B = 100000: still no first-level core class for c = 2, 7, 10, 11; second level 5-6 of 19
    residues; covered share 27-33 % (it grows by about 5 % per factor 5 in B, so it is not saturated:
    the evidence is real but not overwhelming; a proof needs point 3 below).
  - Complete tree searches: primes 2,3,5,7,11,23,29 in search/tmp/cov_s4a.pkl (Q = 8*9*125*7*11*23*29,
    bounds 10000): no tree for any class (38 s). With 47 added (cov_s4b.pkl, Q = ...*47, bounds 12000,
    106822 classes; run_ts.py 2,3,5,7,11,23,29,47 13 13 8) the search was cut by its 240 s limit; only
    37035181 finished (no tree). Log: search/tmp/treesearch_s4b.log.

## New tools of session 4 (run from `lean/`; heredocs and multi-line `python3 -c` are refused by the shell:
## write scripts with the Write tool, one plain command per call)

    python3 ../search/core.py 19 20000 4            # q, B, K -> prints per residue c the core classes; pickle
                                                    # search/tmp/core_<q>_<B>.pkl: (c, k, r mod q^k) -> (fam, letters, m, r, m2)
    python3 ../search/coresum.py 19 2,7,10,11 300 4000 20000   # covered share of the fibres from those pickles
    python3 ../search/core2.py 5,23 5000 3 40 "{5:[1],23:[4,6]}"   # T = two primes; pickle core2_<T>_<B>.pkl: (T-part, r) -> ...
    python3 ../search/coregrid.py ../search/tmp/core2_5_23_5000.pkl 5 5 1 23 3 6   # coverage grid of a two-prime fibre
    python3 ../search/diag5.py db.pkl 5,5,5,23,3,3,2,2,2,7,11,29   # uncovered residues per prime after fixed splits
    python3 ../search/check12.py                    # exact check of the two single-class claims

core.py is complete (for pairs of small letters with product <= B) for A1, B2, B3, A2; A3, B1 only for
a <= 40 B, B4 only for a <= 20000 (result.md 12b explains the filters).

## What to do next

1. DECIDE THE L QUESTION. If the belief above is right, trees give nothing more at this L, and the only
   gain left is more primes in L (29, 47, 11, 43, ...: each multiplies L and removes most sub-classes).
   Still unknown how the scorer handles large L (see "Decision taken" below); I kept the cap at 1.5e8
   because a scorer that loops over all residues mod L would take hours at L = 3.5e9, and the gain is
   only in the 7th decimal of the share. With core.py / core2.py one sees directly which sub-classes
   become provable when a prime p enters L: the T-core classes with first powers; cover.py + rescover.py
   then give the actual cover. Do NOT spend another session on plain tree searches at this L.
2. If one still wants a tree: only 95233321 and 56805841 are candidates. Use diag5.py to see the uncovered
   product set, pick a point with as many coordinates 1 as possible, and look for T-core classes for it
   with core2.py (T = the primes where the coordinate is not 1) with large bounds: these classes may
   contain new large primes that cover.py never sees (cover.py fixes the prime set Q in advance; that
   is why it missed 14195 mod 20539 = 19*23*47). core2.py takes T = "p1,p2[,p3...]" (5 allowed as first
   prime for |T| = 2); summary for three primes: core3sum.py pkl p1 c1 p2 c2 p3.
3. To PROVE that the four 19-classes have no tree (a real theorem about the method): (i) complete list of
   19-core classes for each k: finite for each family, e.g. A2: S = 5e^2 w + 1 = m2 * d, one of m2, d is the
   least residue mod 5ew; branch d = 5ew - 19^k gives (5wc - X)(5we - X) = X^2 + 5w with X = 19^k;
   branch m2 < 5ew gives m2 | t + e with t <= 19^k; (ii) a rigorous bound on the number of core classes
   with given k (needed: < 19^(k-1) * const, heuristically it is polylog in 19^k), then a measure
   argument: sum of 19^(-k) over all core classes in the fibre < 1/19. Level 1 is empty for c = 2, 7, 10, 11
   (computed up to B = 20000, not proved complete).

---

# Notes written at the end of session 3 (still valid)

## Session 3 in one paragraph

No new theorem (still 85, L = 121 687 020, eight open classes: 1 and the seven in `cover.TARGETS`).
New: a FAST family-first search (seconds instead of minutes) and a clear picture of the obstruction
(result.md, Statement 11). The slow tools tree.py / exhaust.py of session 2 are superseded for searching
(exhaust.py stays the only EXHAUSTIVE one).

## New tools (run from `lean/`; the shell refuses `cd x && ...`, `sed -i`, `pkill`, `awk`, `$(...)`)

    python3 ../search/cover.py "2*3*25*7*11*29" 10000 10000 ../search/tmp/cov_X.pkl 14
        # Q (python expression), bound on u*v, bound on a, output, processes.
        # database of family classes meeting the 7 open classes, as j-classes (m', j0), n = n0 + L j.
        # for Q <= 5e7 it also prints the number of uncovered j mod Q (greedy sieve).
        # 0.2 s for Q = 5 (reproduces the exhaustive counts), 8 s for Q = 334950, 52 s for
        # Q = 4*3*25*7*11*29*43*59*79*89*109*139*149*179*199 with bounds 12000 (2.1 million classes).
        # A2 is only enumerated for moduli 5ewt-1 <= 3e6 (M can have millions of divisors: without the
        # bound the run hangs for > 10 minutes), B4 only for a <= 1500, B2 only for e = d*e2, e2 <= 60.
    python3 ../search/treesearch.py DEPTH K ../search/tmp/PREFIX db1.pkl [db2.pkl ...]
        # depth-first tree search in the database, 7 processes (one per class), iterative deepening;
        # at a node all primes p | Q are evaluated, the K with fewest uncovered kids are recursed on.
        # writes PREFIX_<n0>.json when a tree is found.
    python3 ../search/gen_cov.py FiveOverN/Cover.lean ../search/tmp/PREFIX_*.json
        # Lean: mod_121687020_<n0> + lemmas cov_m_r (natural modulus of the family), covtree_M_c.
        # then add `import FiveOverN.Cover` to lean/FiveOverN.lean and `lake build`.
        # TESTED on a hand-made tree for the already proved class 17821441 (search/tmp/mk_test.py ->
        # search/tmp/CoverTest.lean compiles in 2 s). Case distinction = chain of
        # `by_cases n % (M p) < bound` (omega then sees only inequalities; good for large p).
    python3 ../search/diag3.py db.pkl      # per node of the hard thread: uncovered kids per prime

Databases kept in search/tmp: cov_big1.pkl (Q = 8*9*25*7*11*13*17*19*23*29*31*37*41*43, bounds 10000,
841477 classes), cov_big3.pkl (Q = 4*3*25*7*11*29*43*59*79*89*109*139*149*179*199, bounds 12000,
2.1 million classes).

cov_big4.pkl: Q = 16*27*125*49*121*29*43, bounds 40000, 397306 classes, 240 s on 12 processes.
UNFINISHED at the end of session 3 (stopped by time limits, no result either way):
  - complete search in cov_big4.pkl: `run_ts.py 2,3,5,7,11,29,43 16 16 7 ../search/tmp/cov4c ../search/tmp/cov_big4.pkl`
    (a second attempt ran 470 s without a single class finishing; give it 30+ minutes in the background
     or speed treesearch.py up first, see below; it is the first thing to do in session 4);
  - K = 4 iterative search in cov_big4.pkl reached depth 10-11 without a tree (log treesearch_big4.log);
  - complete search in cov_big1.pkl with primes 2,3,5,7,11,29,43,31,37,41 (> 240 s).
treesearch.py does not memoize SUCCESSFUL nodes and re-evaluates leaf() for every prime at every visit:
caching the per-node option list (Mj, j) -> opts would make the complete searches several times faster.
The old cover run with Q containing 59..199 and A2 unbounded hung in a2_classes (millions of divisors);
that is why A2 is bounded now.

## What was learned (details: result.md Statement 11)

- j-space view: the class n0 mod L is provable iff the j-classes of the family classes meeting it contain
  a covering system of Z. Tree = special covering system.
- The uncovered set is nearly a PRODUCT set over the primes: for each splitting prime p the set U_p of
  uncovered residues n mod p depends little on the node. Useless: 13, 17, 19, 23 (p^2 in the modulus),
  and with the present bounds 59..199 (a third to three quarters uncovered). Useful: 5 (1-2 of 5 left),
  3, 11 (1 left after 25), 7 (1-4), 29 (1-6 of 29), 43 (2-6 of 43), 2.
- n = 1 mod p is uncovered for every new prime p in nearly all cases (shadow of Statement 7).
- U_p shrinks slowly when other primes are added to the modulus. A node is finished when some U_p is
  empty. Seen once: class 19213741, node j = 1882 mod 23925 (= 3*25*11*29): the split by 2 covers both
  kids. So trees are a matter of search effort, not excluded.

- COMPLETE search (all orders) with splitting primes 2,3,5,7,11,29,43 in cov_big1.pkl (node moduli
  dividing L*2^3*3^2*5^2*7*11*29*43, letters <= 10000): NO tree for any of the seven classes, 17 s:
      python3 ../search/run_ts.py 2,3,5,7,11,29,43 11 11 7 ../search/tmp/cov1r ../search/tmp/cov_big1.pkl
  (run_ts.py PRIMES START maxdepth K prefix db...: START = maxdepth = total number of prime factors of the
  allowed part of Q and K = number of primes makes the search complete for the database.)
- `diag4.py db.pkl 5,5,3,11,29,2,7,43,2,3,2`: uncovered nodes after a FIXED order of splits; they grow
  (37035181: 1,1,1,1,2,4,14,35,55,165,330). A fixed order never closes; a tree must be adaptive.
- Why n = 1 mod p stays uncovered for a new prime p (heuristic, not a proof): a class with p in its
  modulus has n = -a mod p (A1, A3, B1, B3, B4) or n = -e/t mod p (A2), so n = 1 mod p needs a = -1 mod p
  resp. e + t = 0 mod p: large letters (>= p - 1). So new primes cannot close a node cheaply; closings
  come from REPEATED primes (2, 3, 5, 7 powers) at nodes that already contain 29, 43, 11, or from large
  letters. This says: raise the letter bounds and the powers, not the number of primes.

## What to do next (in this order)

1. Run treesearch longer and smarter. Ideas: (a) order the primes at a node by uncovered count but
   restrict to the useful ones 2, 3, 5, 7, 11, 29, 43 and allow higher powers (Q with 2^5, 3^4, 5^4, 7^3,
   11^2, 29^2, 43^2); (b) raise the bounds UV, A only for the useful primes (the enumeration cost is
   pairs x small divisors; keep the number of primes in Q small and the bounds high, e.g.
   Q = 2^4*3^3*5^3*7^2*11^2*29*43, UV = A = 100000); (c) B4 with a > 1500 by solving u + q f^2 = 0 mod a
   via CRT instead of the loop over f0; (d) general B2.
2. Best classes to attack first: 37035181 (fewest uncovered j: 14 of 334950 at Q = 2*3*25*7*11*29),
   then 19213741, 56805841.
3. If a tree is found: gen_cov.py, import, lake build, score.py + axiom check as below.

---

# Older notes, from the end of session 2 (still valid; the search part of 'TOP PRIORITY' is superseded by cover.py / treesearch.py above)

## TOP PRIORITY for session 3: covering trees (Statement 10 of result.md)

A theorem `mod_L_n0` may be proved by case distinction on n mod L·Q, each sub-class by its own family,
the leaves being lemmas NOT named `mod_M_r` (so L does not grow). Statement 6a shows that no single
family contains one of the nine open classes (other than 1), so this is the only way left to gain at this
L; the best possible is "everything but 1 mod L", uncovered share 1/phi(L) = 4.6e-8 (now 4.6e-7).
The tools exist and are tested end to end on a covered class:

    python3 ../search/tree.py 121687020 n0 DEPTH ../search/tmp/tree_n0.json 2,3,7,11   # search (slow: 3-20 s per node and prime)
    python3 ../search/gen_tree.py FiveOverN/Trees.lean ../search/tmp/tree_*.json       # Lean: mod_L_n0 + aux lemmas
    then add `import FiveOverN.Trees` to lean/FiveOverN.lean (allowed; do NOT touch Solvable.lean) and `lake build`.
    (test done: tmp/tree_test.json -> tmp/TreesTest.lean compiles with `lake env lean`.)

DONE at the very end of session 2: q = 5 (i.e. 25 in the modulus, never used before!) covers all five
sub-classes of 17821441 and of 56248921 -> `lean/FiveOverN/Trees.lean` (generated by gen_tree.py from
search/tmp/tree_d0q5_17821441.json and tree_d0q5_56248921.json; imported by FiveOverN.lean), 85 theorems,
8 classes left: 1, 12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281.
With q = 5 the classes 37035181 and 102473281 have ONE uncovered sub-class, the other five have two:
continue there (split the uncovered sub-class mod 5L by 5 again, 2, 3, 7, 11, 29, ...).
The depth-1 search with q in 5,2,3 (logs search/tmp/tree_d1q5_*.log) FINISHED: no tree for any of the seven
classes (two successive splittings by 2, 3, 5 are not enough). Depth-1 with q in 5,7 for 37035181 and
102473281: the hard child mod 5L keeps 3 of 7 under q=7. A depth-2 search for these two (tree_d2q5_*.log)
and depth-1 with 5,11 (tree_d1q511_*.log) were still running when the session ended; read the logs, they show per node how many
children stay uncovered. Seen so far: 37035181 -> hard child 280409221 mod 5L: q=5 leaves 1 of 5, q=3
leaves 1 of 3, q=2 leaves 2 of 2 (promising: go one level deeper); 102473281 -> hard child 224160301 mod 5L:
q=5 leaves 5 of 5 (125 does not help there; try 2, 3, 7, 11, 29); 12809161 -> child 256183201 mod 5L: q=5
leaves 5 of 5; 95233321 mod 5L: q=5 leaves 1 of 5.
Speed: one node/prime evaluation costs 5-60 s at M = L..5L in pure Python and grows with every factor;
16 processes at once slow each other down. Speeding up exhaust.search is worth the first 10 minutes.
If you regenerate Trees.lean, pass ALL tree json files to gen_tree.py (it rewrites the file).
Base class 1 mod 278460 (exhaust_q.py 278460 5 1 / 278460 25 1): with 25 in the modulus 3 of 5 lifts
stay uncovered (1, 556921, 835381 mod 1392300); with 125: 7 of 25 (1, 835381, 1392301, 2784601, 3341521,
4176901, 5569201 mod 6961500).
NOT FINISHED: `exhaust_q.py 121687020 29 ...` (split of the open classes by 29) was killed by its 20-minute
limit without a result; 280 targets at M = 29L are too slow for the current exhaust.py.
CLOSEST MISS (search with q in 5,11, killed by its time limit): 37035181 -> hard child 280409221 mod 5L ->
under q = 11 only 1 of its 10 sub-classes prime to 11 stays uncovered (under q = 5 also 1 of 5). Start here:
one more level below that child. For 102473281 the hard child 224160301 mod 5L keeps 5 of 10 under q = 11.
BIGGER LESSON: 25 was never in any modulus. Redo the base cover with 5^2 (and maybe 5^3) allowed:
M = 278460*5*Q in runq.py/rescover.py (rescover assumes base 278460; the residual class 1 mod 278460 then
has 5x as many residues, fine). With auxiliary lemmas the moduli of the leaves do not enter L at all, so the
right strategy is: fix L (cap 1.5e8), and prove every class mod L except 1 by trees.

What is known besides (all exhaustive, see result.md Statement 10): no depth-0 tree with q in {2,3,7,11}
for any of the nine classes. Uncovered children: q=2: 1 or 2 of 2; q=3: 1..3 of 3; q=7: 2..4 of 7; q=11: 2..5 of 10.
q=13: 13 of 13 uncovered for seven classes (8 of 13 for 83259541 and 56805841): useless.
Complete search, depth 2 (three successive splittings), q in {2,3} at every node: NO tree for 12809161,
17821441, 19213741, 56248921, 102473281 (2 and 3 leave a persistent uncovered child, e.g. for 56248921
always the child containing 56248921 + L = 177935941; so use 7, 11 and larger primes at the hard child).
Logs: search/tmp/tree_d0_*.log (depth 0, q = 11..23, may be incomplete), tree_d1_*.log (depth 1,
q in 3,2,7,11; started at the very end of session 2, see whether any says "tree found";
if a file search/tmp/tree_d1_<n0>.json exists, run gen_tree.py on it).
Most promising classes (fewest uncovered children): 56248921 (q=2: 1, q=3: 1, q=7: 2, q=11: 2) and
19213741 (q=2: 1, q=3: 2, q=7: 2).
Which primes to use at the nodes (`search/letters.py 121687020 300 residues`, 300 members per class,
solutions with a < 300 and two letters <= 60): for 270-290 of 300 members there is a small solution whose
letters a, u, v contain ONLY primes of L (so what is missing are higher POWERS: 8, 27, 25, 49, 169, 289,
361, 529 in the modulus; q = 5 was never tried as a splitting prime!), and the single extra primes that
occur most often are 29 (75 % of the members), 11, 59, 43, 179, 37, 89, 31, 139, 67, 47.
Ideas to make it work: (1) speed up exhaust.search (pure Python loops over all divisors; restrict a by
congruence first); (2) at a node try many primes q and prefer those where few children stay uncovered,
then recurse on the uncovered children with OTHER primes (mixed moduli, like covering systems);
(3) breadth: 16 cores, one process per class (search/treeall.py); background jobs die after 10 min unless
the Bash timeout is set larger.
The same trick could also replace the L-increasing step: e.g. keep L and prove more classes fully.

Read `result.md` first: it has the mathematics (two master identities, seven families, the classification
4a, the inverse-class pairs 4b, the table of 83 classes, the 10 classes that remain, why class 1 can never
be reached, the check of all n ≤ bound of Statement 8).

## State

- `lean/` builds from clean (`cd lean`, `lake clean`, `lake build`, ~15 s). 85 theorems `mod_M_r`
  (83 in Results.lean + 2 in Trees.lean), L = 121 687 020 = 278460·19·23 = 4·9·5·7·13·17·19·23.
  Uncovered: 8 classes, all ≡ 1 mod 278460:
  1, 12809161, 19213741, 37035181, 56805841, 83259541, 95233321, 102473281.
  Share of primes proved 21897208/21897216 = 0.99999963 (session 1: 0.99999753 with L = 6404580).
  All 85: exact statement accepted by Lean, axioms only propext, Classical.choice, Quot.sound.
  To score: concatenate Results.lean and Trees.lean into one text file and give it to score.py
  (it only greps theorem names), e.g. search/tmp/AllResults.lean.txt.
- `lean/FiveOverN/Basic.lean`: `solvable_A`, `solvable_B`, `solvable_A3`, `solvable_B1`, `Solvable.mul`.
- `lean/FiveOverN/Results.lean` is GENERATED from `search/cover_121687020.json`. Do not edit by hand.
- Fallbacks with smaller L, if a small L turns out to matter: `search/cover_6404580.json` (64 theorems,
  primes 2,3,5,7,13,17,23) and `search/cover_278460.json` (44 theorems, primes 2,3,5,7,13,17).
  Regenerate with gen_lean.py (below).
- Nothing is committed to git (nobody asked for commits).

## Pipeline (pure Python 3, no numpy, no pip). Run from the folder `lean/`

The shell refuses compound commands with `cd x && ...`, `$var` in loops, `$(...)`, heredocs: use single
plain commands with relative paths and write scripts to files. `ls` outside the project folder is blocked;
keep temporary files in `search/tmp/`.

    python3 ../search/runq.py 300000 437            # candidates for M = 278460*437 -> search/tmp/c_437_B300000.pkl (4 min)
    python3 ../search/rescover.py 437 ../search/cover_121687020.json ../search/tmp/c_437_B300000.pkl
    python3 ../search/gen_lean.py ../search/cover_121687020.json FiveOverN/Results.lean 2,3,5,7,13,17,19,23
    lake build
    python3 ../search/score.py FiveOverN/Results.lean ../search/tmp/AxiomCheck.lean   # shares, 21 s for this L
    lake env lean ../search/tmp/AxiomCheck.lean | cut -d: -f2- | sort | uniq -c       # axioms of all theorems
    python3 ../search/verify_small.py 121687020 100000000000000 6 1,12809161,...      # Statement 8

- `search.py`: candidate classes (m, r), m | M, of the seven families (function `candidates(M, B)`), and
  the old full-sieve cover (do not use the cover for M > 1e7: it builds a Python list of size M).
- `cand_time.py M B out.pkl`, `runq.py B Q1 Q2 ...` (parallel, M = 278460·Q, pickles in search/tmp).
  Time is dominated by the B4 loop, 30 s – 4 min per Q for Q < 540; M = 278460·7·19·23 with B = 3000 did
  not finish in 10 minutes (background jobs are killed after 10 minutes unless a longer timeout is given).
- `rescover.py Q out.json pickles...`: NEW, cover that tracks only the residues 1 + 278460k, k mod Q;
  output = the 38 base classes + the chosen residual classes. `resall.py B Q1 Q2 ...` runs it for many Q.
- `gen_lean.py`: last argument = primes p for which `mod_p_0` is emitted (the primes dividing M).
- `duality.py cands.pkl`: tests closure of the candidate classes under r -> 1/r.
- `assemble.py`, `tmp/tail.md`, `table.py`: how result.md sections 4b–9 were produced (table from the json).

## Decision taken: L is capped at about 1.5e8

I do not know how the scoring script computes the shares modulo L. A plain pure-Python sieve takes 21 s at
L = 1.2e8 (score.py), so a sieve-type scorer is fine there; at 1e9 and beyond it is not. Under this cap
Q = 19·23 is the best of the Q I tried (table in result.md, Statement 9): 46, 77, 92, 133, 161, 207, 209,
253, 299, 391, 529, 539 are all worse. Bound B = 300000 instead of 3000 brought the uncovered classes from
12 to 10. If a later session learns that the scorer handles large L, the next primes to add are 7 (→49),
11, 29, 43 (each keeps a fraction 0.2–0.6 of the residual classes), and rescover.py makes that cheap; the
candidate enumeration (B4 loop over f0 in range(a)) is then the bottleneck and should be restricted to
classes meeting 1 mod 278460 before enumerating.

## What is new mathematically in session 2

- Statement 4a: complete proof that A1–A3, B1–B4 are the only families with polynomial letters.
- Statement 4b: A2↔A2, A1↔B2 and B3(a·a' = 1+5f²w) come in pairs of inverse classes r, 1/r. The uncovered
  sets are almost, not exactly, closed under inversion ((11 mod 19, 6 mod 23) is uncovered, its inverse
  (7, 4) is covered by B1). No rule found for A3, B1, B4.
- Statement 8: every n ≤ the bound given there is solvable (explicit solutions for all n in the open
  classes, small letters always suffice: two letters ≤ 120, a ≤ 229 up to 1e14).

- Statement 6a + `exhaust.py`: provably exhaustive search for the families containing a given class
  n0 mod M (6.7 s for 11 classes at M = L). `exhaust_test.py` validates it against the cover.
  `exhaust_q.py L q residues out.json`: how the open classes split mod L*q (q = 2: 15 of 20 stay,
  q = 7: 34 of 70 stay, both counts including the class of 1).

## Ideas not yet tried

- Non-polynomial ideas for the class of 1: nothing found. Statement 7 + 4a show that no parametric
  identity can do it.
- Is there an involution behind 4b that explains the near-symmetry for B1/B4/A3?
