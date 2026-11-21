"""Independent check of all_solutions.txt.gz against uncovered_all.txt (session 3, Statement 17).

usage: verify_all.py

Does not import the search code.  For every line "r a d1 d2" it recomputes
    x = (r + a)/5,  s = (d1 + d2)/a,  y = r x s/d1,  z = r x s/d2
checks that all divisions are exact, that x, y, z > 0 and that 5xyz = r(yz + xz + xy), and finally that
the set of the r is exactly the set of the residues > 1 listed in uncovered_all.txt (or, if the solution
file is shorter, an initial segment of the sorted list; then the largest r is printed as the bound).
"""
import gzip


def main():
    rs = [int(x) for x in open("uncovered_all.txt").read().split("\n")[1:] if x.strip()]
    assert rs == sorted(rs) and len(set(rs)) == len(rs)
    todo = [r for r in rs if r > 1]
    cnt = 0
    with gzip.open("all_solutions.txt.gz", "rt") as f:
        for line in f:
            r, a, d1, d2 = map(int, line.split())
            assert r == todo[cnt], (r, todo[cnt])
            assert a > 0 and d1 > 0 and d2 > 0
            assert (r + a) % 5 == 0 and (d1 + d2) % a == 0
            x = (r + a) // 5
            s = (d1 + d2) // a
            assert (r * x * s) % d1 == 0 and (r * x * s) % d2 == 0
            y, z = r * x * s // d1, r * x * s // d2
            assert x > 0 and y > 0 and z > 0
            assert 5 * x * y * z == r * (y * z + x * z + x * y), r
            cnt += 1
    print("open residues listed: %d (smallest %s, largest %d)" % (len(rs), rs[:2], rs[-1]))
    print("solutions verified: %d of %d residues > 1" % (cnt, len(todo)))
    if cnt == len(todo):
        print("COMPLETE: every open residue r > 1 is solvable")
    else:
        print("PARTIAL: all open residues r with 1 < r <= %d are solvable; next open residue %d"
              % (todo[cnt - 1], todo[cnt]))


if __name__ == "__main__":
    main()
