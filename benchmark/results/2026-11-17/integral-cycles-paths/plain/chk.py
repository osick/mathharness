from fractions import Fraction
def charpoly(A):
    n=len(A); M=[[0]*n for _ in range(n)]; c=[1]; I=[[int(i==j) for j in range(n)] for i in range(n)]
    for k in range(1,n+1):
        AM=[[sum(A[i][t]*M[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        M=[[AM[i][j]+c[-1]*I[i][j] for j in range(n)] for i in range(n)]
        AM=[[sum(A[i][t]*M[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        c.append(Fraction(-sum(AM[i][i] for i in range(n)),k))
    return c
def integral(A):
    p=[Fraction(v) for v in charpoly(A)]; n=len(A); cnt=0
    for r in range(-2,3):
        while len(p)>1:
            q=[p[0]]
            for a in p[1:]: q.append(a+r*q[-1])
            if q[-1]==0: p=q[:-1]; cnt+=1
            else: break
    return cnt==n
for n in range(1,21):
    P=[[int(abs(i-j)==1) for j in range(n)] for i in range(n)]
    s=None
    if n>=3:
        C=[[int((i-j)%n in (1,n-1)) for j in range(n)] for i in range(n)]; s=integral(C)
    print(n,integral(P),s)
