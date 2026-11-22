# What the harness presents as proved

Every statement that `mh status` shows as reviewed or verified, in the order of the argument.

## The first term at or above a square lies just above that square [entry-offset] - reviewed

Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$.
For each integer $r \ge 1$ the set $\{a_k : a_k \ge r^2\}$ is nonempty and has a least element, which we denote
$e_r$. Moreover
$$0 \le e_r - r^2 \le r - 1 .$$
Writing $x_r := e_r - r^2$, this says $x_r \in \{0, 1, \dots, r-1\}$.

**Proof.** Every term is a positive integer, and $a_{k+1} - a_k = \lfloor \sqrt{a_k}\rfloor \ge 1$, so the sequence is strictly
increasing and $a_k \ge k$. In particular it is unbounded, so $\{a_k : a_k \ge r^2\}$ is nonempty; being a
nonempty set of positive integers it has a least element $e_r$. By definition $e_r \ge r^2$, which gives the lower
bound.

For $r = 1$: $a_1 = 1$ is the least term of the sequence, so $e_1 = 1$ and $x_1 = 0 = r-1$, which proves the claim.

Let $r \ge 2$ and write $e = e_r = a_k$. Since $a_1 = 1 < r^2$ and $e \ge r^2$, we have $k \ge 2$. Put $c = a_{k-1}$.
Then $c < e$, and $c$ is not $\ge r^2$, since otherwise $c$ would be a term $\ge r^2$ smaller than $e$, contrary to the
minimality of $e$. So $c \le r^2 - 1$, hence $\sqrt{c} < r$ and $\lfloor\sqrt{c}\rfloor \le r-1$. Therefore
$$e = a_k = c + \lfloor \sqrt{c}\rfloor \le (r^2 - 1) + (r - 1) < r^2 + r - 1,$$
so $e - r^2 \le r - 2 \le r-1$. $\blacksquare$

## A square occurs in the sequence exactly when its entry offset is zero [square-iff-zero-offset] - reviewed

Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$, and let
$e_r = \min\{a_k : a_k \ge r^2\}$, $x_r = e_r - r^2$ for $r \ge 1$ (as in [[entry-offset]]). Then for every integer
$r \ge 1$: the number $r^2$ is a term of the sequence if and only if $x_r = 0$.

**Proof.** Suppose $r^2 = a_k$ for some $k$. Then $r^2$ is a term $\ge r^2$, so $e_r \le r^2$; also $e_r \ge r^2$ by definition.
Hence $e_r = r^2$ and $x_r = 0$.

Conversely, if $x_r = 0$ then $r^2 = e_r$, and $e_r$ is a term of the sequence by definition. $\blacksquare$

## How the entry offset passes from one block to the next [offset-recursion] - reviewed

Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$, let
$e_r = \min\{a_k : a_k \ge r^2\}$ and $x_r = e_r - r^2$ for integers $r \ge 1$ (as in [[entry-offset]], so
$0 \le x_r \le r-1$). Then for every integer $r \ge 1$:

1. if $x_r \ge 1$, then $x_{r+1} = x_r - 1$;
2. if $x_r = 0$, then $x_{r+1} = r - 1$.

**Proof.** Fix $r \ge 1$, put $e = e_r$ and $x = x_r$, so $e = r^2 + x$.

*Step inside a block.* If $a_j$ is a term with $r^2 \le a_j < (r+1)^2$, then $\lfloor\sqrt{a_j}\rfloor = r$, so
$a_{j+1} = a_j + r$. Since $e$ is a term with $r^2 \le e$, the terms $e, e+r, e+2r, \dots$ are successive terms of the
sequence as long as they stay below $(r+1)^2$: by induction on $i$, if $e + (i-1)r$ is a term below $(r+1)^2$, then
$e + ir$ is the next term. (Note $e < (r+1)^2$ by [[entry-offset]], since $x \le r-1 < 2r+1$.)

*Exit from the block.* Let $m \ge 1$ be the least integer with $e + mr \ge (r+1)^2$. For $0 \le i \le m-1$ the number
$e+ir$ is a term below $(r+1)^2$, hence $e+mr$ is the successor of the term $e+(m-1)r < (r+1)^2$, so $e+mr$ is the
first term $\ge (r+1)^2$ after $e$. Since no term below $e$ is $\ge r^2$ and the sequence is increasing, $e+mr$ is the
least term $\ge (r+1)^2$, that is, $e_{r+1} = e + mr$. The condition $e+ir \ge (r+1)^2$ reads $ir \ge 2r+1-x$, so
$m$ is the least positive integer with $mr \ge 2r+1-x$.

*Case $x = 0$.* We need $mr \ge 2r+1$. For $m=2$, $2r < 2r+1$ fails; for $m = 3$, $3r \ge 2r+1$ holds since $r \ge 1$.
So $m = 3$ and $e_{r+1} = r^2 + 3r = (r+1)^2 + (r-1)$, i.e. $x_{r+1} = r-1$. This is (2).

*Case $1 \le x \le r-1$.* We need $mr \ge 2r+1-x$. For $m=1$ this would need $x \ge r+1$, which is false; for $m=2$,
$2r \ge 2r+1-x$ holds since $x \ge 1$. So $m = 2$ and $e_{r+1} = r^2 + x + 2r = (r+1)^2 + (x-1)$, i.e.
$x_{r+1} = x-1$. This is (1). $\blacksquare$

## The indices r with zero offset are exactly the powers of 2 [zero-set-powers-of-two] - reviewed

Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$, let
$x_r = \min\{a_k : a_k \ge r^2\} - r^2$ for $r \ge 1$ (as in [[entry-offset]]), and let
$Z = \{ r \ge 1 : x_r = 0 \}$. Then $Z = \{2^n : n \ge 0\}$.

**Proof.** *Claim A.* If $r \in Z$, then $2r \in Z$, and no integer $s$ with $r < s < 2r$ lies in $Z$.

Let $r \in Z$. We show by induction on $i$, for $0 \le i \le r-1$, that $x_{r+1+i} = r-1-i$.
For $i = 0$: $x_r = 0$ and [[offset-recursion]] (2) give $x_{r+1} = r-1$.
If $0 \le i \le r-2$ and $x_{r+1+i} = r-1-i$, then $x_{r+1+i} = r-1-i \ge 1$, so [[offset-recursion]] (1) gives
$x_{r+2+i} = r-2-i$, which completes the induction.

Taking $i = r-1$ gives $x_{2r} = 0$, so $2r \in Z$. For $0 \le i \le r-2$ we have $x_{r+1+i} = r-1-i \ge 1$, so
$r+1+i \notin Z$; these values $r+1+i$ are exactly the integers $s$ with $r < s < 2r$. This proves Claim A.

*Claim B.* $1 \in Z$. Indeed $e_1 = 1$ (the least term of the sequence is $a_1 = 1$), so $x_1 = 0$.

*Conclusion.* By Claim B and Claim A, induction gives $2^n \in Z$ for every $n \ge 0$. Conversely, let $z \in Z$ and
choose $n \ge 0$ with $2^n \le z < 2^{n+1}$. Since $2^n \in Z$, if $z > 2^n$ then $2^n < z < 2^{n+1} = 2\cdot 2^n$
would contradict Claim A. Hence $z = 2^n$. Therefore $Z = \{2^n : n \ge 0\}$. $\blacksquare$

## The perfect squares in the sequence are exactly the powers of 4 [main] - reviewed

Let $(a_k)_{k\ge 1}$ be defined by $a_1 = 1$ and $a_{k+1} = a_k + \lfloor \sqrt{a_k}\rfloor$ for $k \ge 1$.
Then the set of perfect squares $s^2$ ($s \ge 1$ an integer) that occur as terms $a_k$ is exactly
$\{4^n : n \ge 0\}$. Thus each $4^n = (2^n)^2$ occurs, and no other perfect square does.

**Proof.** Let $e_r = \min\{a_k : a_k \ge r^2\}$ and $x_r = e_r - r^2$ for $r \ge 1$, and let $Z = \{ r \ge 1 : x_r = 0\}$.
Let $s \ge 1$ be an integer.

Step 1. By [[square-iff-zero-offset]], the square $s^2$ occurs in the sequence if and only if $x_s = 0$, that is,
if and only if $s \in Z$.

Step 2. By [[zero-set-powers-of-two]], $Z = \{2^n : n \ge 0\}$. So $s \in Z$ if and only if $s = 2^n$ for some
$n \ge 0$.

Step 3. Combining the two steps, $s^2$ occurs in the sequence if and only if $s = 2^n$ for some $n \ge 0$, that is,
if and only if $s^2 = 4^n$ for some $n \ge 0$. Since every perfect square is $s^2$ for a unique integer $s \ge 1$,
the set of perfect squares occurring in the sequence is exactly $\{4^n : n \ge 0\}$. $\blacksquare$

The argument is only the reduction of Steps 1 and 2; all of the mathematical content sits in the two cited
statements, which are separately reviewed.

