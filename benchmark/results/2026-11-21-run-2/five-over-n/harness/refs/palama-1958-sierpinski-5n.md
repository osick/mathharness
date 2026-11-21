# Palamà 1958: 5/n for all n not of the form 1260m + 1, and for all n ≤ 922321

**Citation.** Giuseppe Palamà, *Su di una congettura di Sierpiński relativa alla possibilità in numeri naturali
della 5/n = 1/x_1 + 1/x_2 + 1/x_3*, Bollettino dell'Unione Matematica Italiana, Serie 3, **13** (1958), no. 1,
65-72. Zbl 0123.04208. http://www.bdim.eu/item?id=BUMI_1958_3_13_1_65_0 (open access, Biblioteca Digitale
Italiana di Matematica).

**Read:** in full (8 pages, in Italian), 2026-11-21.

**Files.**
- The paper (scan; file pages 3-10 are pp. 65-72): `refs/src/palama-1958/palama-1958-congettura-di-sierpinski-5n.pdf`
- This file is the text copy; passages typed from the page images.
- The companion paper G. Palamà, *Su di una congettura di Schinzel*, Boll. Un. Mat. Ital. (3) 14 (1959), 82-94
  (`refs/src/palama-1959/palama-1959-congettura-di-schinzel.pdf`; pp. 82-88 read) concerns sums
  1/x_1 ± 1/x_2 ± 1/x_3 with signs and general numerator m; it has nothing further on 5/n with three positive
  unit fractions in the part I read.

## Statements (verbatim, Italian)

Page 65, introduction (equation (1) is 5/n = 1/x_1 + 1/x_2 + 1/x_3):

> W. Sierpiński (1) ha congetturato che la (1) è possibile in numeri naturali (in questo Lavoro ci occupiamo
> soltanto di soluzioni in numeri naturali anche se ciò non è detto ogni volta esplicitamente) qualunque sia
> l'intero e positivo n > 1 ed ha verificato tale sua congettura per tutti i numeri naturali ≤ 1000.
> Ora noi dimostriamo quì che la (1) è possibile per ogni intero e positivo che non è della forma 1260m + 1
> (da questo teorema seguono senza altro i risultati di Sierpiński relativi ad n ≤ 1000) e proveremo per gli n
> di questa forma che la (1) è possibile in numeri naturali per n ≤ 922 321.

Page 66, the parametrisation used throughout (formulas (4)):

> x_1 = (n + k)/5,  x_2 = (n x_1 + A')/k,  x_3 = (n x_1 + B')/k.    (4)
> se x_i sono interi.

with, just before, "1 ≤ k ≤ 2n" and "A'B' = x_1^2 n^2".

Page 68:

> Teorema 1°. - La 5/n = 1/x_1 + 1/x_2 + 1/x_3 è possibile in numeri naturali per ogni n ≠ 1260 m + 1.

Page 70, Teorema 2° (I do not copy the list of residues; it fills ten lines of p. 70):

> Teorema 2°. - Se non è possibile la (1) lo è soltanto per i valori di n = 1260 l' + 1, quando l' è dato da
> l' = 715 m + r, (m = 1, 2, ...), essendo r = 5, 7, 8, 17, 18, 22, 30, ... [list], 710.

Pages 70-71: Teorema 3° and Teorema 4° give lists of residues s of l' modulo 323 = 17 * 19 and u of l' modulo
713 = 23 * 31 for which (1) is possible.

Page 72:

> Teorema 5°. - La (1) è possibile in numeri naturali per ogni n < 900 901.
> Teorema 6°. - La (1) è possibile in numeri naturali per ogni n ≤ 922 321.

(900901 = 1260 * 715 + 1 and 922321 = 1260 * 732 + 1.)

Page 72, closing remark:

> 6. Con i risultati contenuti in questa Nota è agevole spingere più oltre la ricerca, cioè provare la
> possibilità della (1) per n > 922 321 e, se si vuole, stabilire altre forme lineari di l' per cui la (1) è
> possibile.

## The table of p. 69

For n = 1260 l' + 1 the table lists linear forms of l' together with a value of k and of A' for which (4)
gives a solution. As I read the scan, the forms are:

5l''+1, 5l''+4; 11l''+1, +2, +3, +9; 22l''+5; 13l''+1, +2, +10; 17l''+1, +8, +12; 19l''+2, +3, +7, +9, +14, +15;
23l''+1, +2, +3, +14; 29l''+20, +26; 31l''+7, +15, +17, +23; 38l''+27; 41l''+15, +20; 43l''+33; 47l''+21, +22;
59l''+14, +22; 61l''+15, +32; 67l''+21; 71l''+4, +20; 79l''+21; 83l''+11, +55; 89l''+18, +19; 103l''+30, +47;
107l''+14; 113l''+26; 239l''+125; 251l''+50; 277l''+82; 449l''+160.

**Caution.** The entries are small print in a scan. `python3 -I notes/lit-tools/check_palama_rows.py` checks
19 rows with constant A' for 500 parameter values each, in exact arithmetic (a sanity check, not a proof).
Seventeen pass as read. Two do not pass as I first read them (19l''+2 with k = 19, A' = 2^2; 23l''+14 with
k = 69, A' = 23) and pass with A' = 2^3 and A' = 2 * 23, which is what the congruence A' ≡ -n x_1 (mod k)
forces; I take these to be my misreadings of the scan, but whoever uses the table must re-read it.

In terms of n: the two rows with modulus 5 say that n ≡ 1 (mod 1260) with n ≡ 11 or 16 (mod 25) is solvable
(k = 14 resp. k = 9, A' = 25); this agrees with the project's own exploration ("25: 3/5" not reached, journal
note of 2026-11-21).

## What it means for this project

- Theorem 1° is the predecessor of the 278460 result: modulus 1260 = 2^2 * 3^2 * 5 * 7. The project's Lean
  theorem with modulus 278460 = 1260 * 13 * 17 contains it.
- The bound 922321 is long superseded (see `refs/pomerance-weingartner-2026-exceptions.md`).
- The table is a ready list of further one-parameter identities inside the class of 1 mod 1260, for primes up
  to 449 and for the prime power 25, each given by two numbers (k, A'). In the project's terms each row is one
  polynomial identity; none of them can cover a class containing 1
  (`refs/schinzel-2000-polynomial-denominators.md`).
