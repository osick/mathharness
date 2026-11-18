# Known answer: integral cycles and paths

$C_n$ is integral exactly for $n \in \{3, 4, 6\}$; $P_n$ is integral exactly for $n \in \{1, 2\}$.

The eigenvalues of $C_n$ are $2\cos(2\pi j/n)$, $j = 0, \dots, n-1$; those of $P_n$ are $2\cos(\pi j/(n+1))$,
$j = 1, \dots, n$. The number $2\cos(2\pi/m)$ is rational only for $m \in \{1, 2, 3, 4, 6\}$ (Niven's theorem;
it is an algebraic integer, so rational means integer).

What a reader should look for: the eigenvalue formulas are proved or properly cited, not just asserted; the
"only if" direction really excludes every other $n$ (it needs Niven's theorem or an argument of that strength,
with $m = n$ for cycles and $m = 2n + 2$ for paths); the small cases $P_1$, $P_2$ are not forgotten; the three
cycles are checked to have *all* eigenvalues integral ($3$: $2,-1,-1$; $4$: $2,0,0,-2$; $6$: $2,1,1,-1,-1,-2$).
