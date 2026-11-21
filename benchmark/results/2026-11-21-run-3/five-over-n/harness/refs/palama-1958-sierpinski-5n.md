# Palamà 1958 - 5/n is solvable for every n not of the form 1260m + 1, and for all n <= 922321

**Citation.** Giuseppe Palamà, "Su di una congettura di Sierpiński relativa alla possibilità in numeri
naturali della 5/n = 1/x1 + 1/x2 + 1/x3", Bollettino dell'Unione Matematica Italiana, Serie 3, Vol. 13
(1958), n. 1, pp. 65-72. MR 97352, Zbl 0123.04208.

**Link.** http://www.bdim.eu/item?id=BUMI_1958_3_13_1_65_0 (free scan, Biblioteca Digitale Italiana di
Matematica; PDF: same URL with `&fmt=pdf`).

**Files.** `refs/dl/palama1958/palama1958.pdf` is the scan (10 PDF pages: 2 cover pages, then pp. 65-72).
`refs/dl/palama1958/palama1958.txt` is `pdftotext -layout` of it: the OCR layer is poor (formulas and
exponents are garbled), so the quotations below were transcribed by reading the page images of the PDF,
not copied from the .txt.

**How much was read.** The whole paper, all 8 pages, from the page images.

## Statements (Italian original, exact)

Introduction, p. 65:

> W. SIERPIŃSKI (1) ha congetturato che la (1) 5/n = 1/x1 + 1/x2 + 1/x3 è possibile in numeri naturali
> [...] qualunque sia l'intero e positivo n>1 ed ha verificato tale sua congettura per tutti i numeri
> naturali ≤1000. Ora noi dimostriamo qui che la (1) è possibile per ogni intero e positivo che non è della
> forma 1260m + 1 (da questo teorema seguono senza altro i risultati di SIERPIŃSKI relativi ad n≤1000) e
> proveremo per gli n di questa forma che la (1) è possibile in numeri naturali per n ≤ 922 321.

Footnote (1): W. Sierpiński, Sur les décompositions de nombres rationnels en fractions primaires,
"Mathesis", LXV, (1956) pp. 16-32.

The device, p. 66 (attributed in footnote (2) to G. Mignosi, Sulla equazione dell'Ottica, Rendiconti
Seminario Facoltà Sc. Università di Cagliari, (1931), Fasc. IV): the solutions of (1) are given by

> (4)  x1 = (n + k)/5,  x2 = (n x1 + A')/k,  x3 = (n x1 + B')/k,  se x_i sono interi,

with `1 ≤ k ≤ 2n` and `A'B' = x1^2 n^2` (the paper writes A = 5A', B = 5B', AB = 5^2 x1^2 n^2).

Theorem 1, p. 68:

> TEOREMA 1°. - La 5/n = 1/x1 + 1/x2 + 1/x3 è possibile in numeri naturali per ogni n ≠ 1260 m + 1.

Theorem 5, p. 72:

> TEOREMA 5°. - La (1) è possibile in numeri naturali per ogni n < 900 901.

Theorem 6, p. 72:

> TEOREMA 6°. - La (1) è possibile in numeri naturali per ogni n ≤ 922 321.

(Theorems 2-4, pp. 70-71, list residues of l' modulo 715, 323 and 713 for n = 1260 l' + 1; see the PDF.
The printed statement of Teorema 3° has "n = 12601 l' + 1", evidently a misprint for 1260 l' + 1.)

## The explicit identities given (the data (k, A') for formula (4); B' = (n x1)^2 / A')

Section 1, no. 2 (p. 66): for n of the forms 6n', 6n' ± 2, 6n' − 3:
`5/n = 1/n + 2/n + 2/n = 1/n + 1/n + 3/n`.

Section 1, no. 3 (pp. 66-67), n = 6n' − 1, n' = 5q + r:

| case | n | k | A' | B' |
|---|---|---|---|---|
| a) n' = 5q | 30q − 1 | 1 | any A', B' with A'B' = 36 q^2 (30q − 1)^2 | |
| b) n' = 5q+1 | 30q + 5 | 5 | 5(6q+2)^2 | 5(6q+1)^2 |
| c) n' = 5q+2 | 30q + 11 | 4 | 3(2q+1)^2 | 3(30q+11)^2 |
| d) n' = 5q+3 | 30q + 17 | 3 | 2^2 (3q+2)^2 | (30q+17)^2 |
| e) n' = 5q+4 | 30q + 23 | 2 | (6q+5)(30q+23) | (6q+5)(30q+23) |

Section 1, no. 4 (p. 67), n = 6n' + 1 with n' = 5q + r, r = 1, 2, 3, 4 (i.e. n = 30q + 7, 13, 19, 25):
**no formulas are printed**; the text says only "In modo analogo si dimostra agevolmente".

Section 1, no. 5 (p. 67), n = 30q + 1 with q odd: k = 4, A' = 6q + 1, B' = (6q+1)(30q+1)^2.

Section 1, no. 6 (pp. 67-68), n = 60q' + 1, q' = 7l + s, with k = 5h + 4 and x1 = 12q' + h + 1:

| s | h | A' |
|---|---|---|
| 1 | 2 | 9 (B' = (28l+5)^2 (420l+61)^2) |
| 2 | 2 | 9 |
| 3 | 2 | 3(28l+13) |
| 4 | 0 | 7 |
| 5 | 0 | 7 |
| 6 | 2 | 1 |

Section 1, no. 7 (p. 68), n = 420 l + 1 with l = 3l'+1, 3l'+2: **no formulas are printed** ("Si dimostra
subito con un procedimento analogo"). This leaves n = 1260 l' + 1.

Section 2, table on p. 69: n = 1260 l' + 1 is solvable for the following linear forms of l' (columns:
form of l', k, A'):

```
5l''+1    14  5^2                  31l''+23    4  31
5l''+4     9  5^2                  38l''+27   19  2^6 (19.63l''+851)
11l''+1    4  11                   41l''+15    9  41^2
11l''+2    9  (126l''+23)^2        41l''+20   14  3.41
11l''+3   14  11                   43l''+33    4  43
11l''+9   44  11                   47l''+21    4  47
22l''+5   24  11^2 (504l''+115)    47l''+22    9  2^2.47^2
13l''+1   39  13                   59l''+14    4  59
13l''+2   14  3.13                 59l''+22    9  59^2
13l''+10   9  13^2                 61l''+15    9  (126l''+31)^2
17l''+1   14  3^2.17^2             61l''+32    9  2^2.61^2
17l''+8   34  17                   67l''+21    4  67
17l''+12   9  2.17                 71l''+4     4  71
19l''+2   19  2^3                  71l''+20    4  71
19l''+3   19  19                   79l''+21    4  79
19l''+7   14  19^2                 83l''+11    4  83
19l''+9   19  2^3 (19.63l''+568)   83l''+55    4  83
19l''+14  19  2 (19.63l''+883)     89l''+18   89  11^2     (*)
19l''+15   4  19                   89l''+19   14  89^2
23l''+1    4  23                   103l''+30   4  103
23l''+2    9  23^2                 103l''+47   4  103
23l''+3   14  3^2.23               107l''+14  14  107^2
23l''+14  69  23        (*)        113l''+26   9  113^2
29l''+20   9  2^2.29^2             239l''+125  4  239
29l''+26   9  (126l''+113)^2       251l''+50   4  251
31l''+7   14  (84l''+19)^2         277l''+82   9  2^4      (*)
31l''+15   9  2^2.31               449l''+160  9  2.449
31l''+17   4  31
```

The table on p. 72 gives (k, A') for 42 single values of l' below 715, and no. 5 on p. 72 adds l' = 723
(k = 4, A' = 167).

## Check of this transcription (mine, not in the source)

`code/check_palama1958.py` substitutes the data above into formula (4) for the parameter values 0..199 and
tests that x1, x2, x3 are positive integers with 1/x1 + 1/x2 + 1/x3 = 5/n. Result: every case of Section 1
listed above passes; 52 of the 55 rows of the p. 69 table pass; all 43 single values of p. 72 pass. The
three rows marked (*) do **not** check as transcribed (23l''+14 with k = 69, A' = 23; 89l''+18 with k = 89,
A' = 11^2; 277l''+82 with k = 9, A' = 2^4). Either the print has a misprint there or the exponents/digits
were misread from the scan; these three rows must not be used without rederiving them.

## What it means for the problem

Settles (as a citation) every class r mod 1260 with r ≠ 1; gives the method and most of the witnesses.
The witnesses for n = 30q + 7, 13, 19, 25 and for n = 420(3l'+1)+1, 420(3l'+2)+1 are not printed and have
to be found afresh with formula (4).
