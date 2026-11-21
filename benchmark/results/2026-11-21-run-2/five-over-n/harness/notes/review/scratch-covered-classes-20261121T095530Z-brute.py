# Referee scratch (covered-classes, 20261121T095530Z).
# Independent brute force: for each n in range, find x<=y<=z positive with 5xyz = n(yz+xz+xy).
import sys


def solve(n):
    # 5/n = 1/x+1/y+1/z, x<=y<=z ; x > n/5, x <= 3n/5
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        num = 5 * x - n
        den = n * x
        if num <= 0:
            continue
        # 1/y+1/z = num/den, y>=x, y > den/num, y <= 2den/num
        ylo = max(x, den // num + 1)
        yhi = 2 * den // num
        for y in range(ylo, yhi + 1):
            a = num * y - den
            b = den * y
            if a > 0 and b % a == 0:
                return (x, y, b // a)
    return None


N = int(sys.argv[1])
bad = []
for n in range(2, N + 1):
    s = solve(n)
    if s is None:
        bad.append(n)
    else:
        x, y, z = s
        assert x > 0 and y > 0 and z > 0
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("unsolved n in [2,%d]:" % N, bad)
