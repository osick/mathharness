# Known answer: exactly the powers of 4

The perfect squares in the sequence are exactly $4^m$, $m \ge 0$. (Checked by computation for the first two
million terms: $1, 4, 16, \dots, 4^{19}$ and no other square.)

A proof: write a term as $a = r^2 + s$ with $0 \le s \le 2r$. From $r^2 + s$ with $0 \le s \le r$ two steps lead
to $(r+1)^2 + (s - 1)$; so from $r^2 + s$ with $1 \le s \le r$ the "excess" $s$ drops by one every two steps
while $r$ grows by one, and a square $(r + s)^2$ is reached. Starting from the square $r^2$ ($s = 0$) the next
term is $r^2 + r$, which has excess $r$ over $r^2$, and following the pattern the next square reached is
$(2r)^2$, with no square in between. Since $a_1 = 1$, the squares are $1, 4, 16, \dots$

What a reader should look for: the induction has to control the terms *between* two squares (that none of them
is a square), including the terms with $r < s \le 2r$; many write-ups prove only that the powers of 4 occur.
