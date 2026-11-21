"""Referee scratch for classes-mod-60: brute force with no identities, to look for a counterexample."""


def solve(n):
    # x smallest: 1/x < 5/n <= 3/x  ->  n/5 < x <= 3n/5
    for x in range(n // 5 + 1, 3 * n // 5 + 1):
        p = 5 * x - n          # 5/n - 1/x = p/q
        q = n * x
        if p <= 0:
            continue
        # 1/y < p/q <= 2/y  ->  q/p < y <= 2q/p
        for y in range(max(x, q // p + 1), 2 * q // p + 1):
            num = p * y - q
            den = q * y
            if num > 0 and den % num == 0:
                return (x, y, den // num)
    return None


bad = []
for n in range(2, 400):
    s = solve(n)
    if s is None:
        bad.append(n)
    else:
        x, y, z = s
        assert 5 * x * y * z == n * (y * z + x * z + x * y)
print("n in [2,400) with no solution at all:", bad)
print("n=0 solutions with x,y,z in 1..5:",
      [(x, y, z) for x in range(1, 6) for y in range(1, 6) for z in range(1, 6) if 5 * x * y * z == 0])
print("n=1 solutions with x<=y<=z<=200:",
      [(x, y, z) for x in range(1, 201) for y in range(x, 201) for z in range(y, 201)
       if 5 * x * y * z == (y * z + x * z + x * y)][:3])
