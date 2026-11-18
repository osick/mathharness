"""Sanity check (not part of any proof): which C_n (3<=n<=30) and P_n (1<=n<=30) are integral.
Exact integer arithmetic: characteristic polynomial by Faddeev-LeVerrier (Fractions), then the graph is
integral iff the polynomial is a product of (t - r) with integers r in [-2, 2] (eigenvalues of a graph of
max degree 2 lie in [-2, 2])."""
from fractions import Fraction


def adj(n, cycle):
    A = [[0] * n for _ in range(n)]
    for k in range(n - 1):
        A[k][k + 1] = A[k + 1][k] = 1
    if cycle:
        A[0][n - 1] = A[n - 1][0] = 1
    return A


def matmul(X, Y):
    n = len(X)
    return [[sum(X[i][k] * Y[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def charpoly(A):
    """Coefficients [1, c1, ..., cn] of det(tI - A), highest degree first."""
    n = len(A)
    coeffs = [Fraction(1)]
    M = [[Fraction(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        M = matmul(A, M)
        for i in range(n):
            M[i][i] += coeffs[-1]
        AM = matmul(A, M)
        c = -sum(AM[i][i] for i in range(n)) / k
        coeffs.append(c)
    return coeffs


def divide_root(p, r):
    """Synthetic division by (t - r); returns quotient or None if r is not a root."""
    q = [p[0]]
    for c in p[1:]:
        q.append(c + r * q[-1])
    return q[:-1] if q[-1] == 0 else None


def integral(A):
    p = charpoly(A)
    for r in range(-2, 3):
        while len(p) > 1:
            q = divide_root(p, r)
            if q is None:
                break
            p = q
    return len(p) == 1


cyc = [n for n in range(3, 31) if integral(adj(n, True))]
pth = [n for n in range(1, 31) if integral(adj(n, False))]
print("integral cycles:", cyc)
print("integral paths:", pth)
assert cyc == [3, 4, 6] and pth == [1, 2]
