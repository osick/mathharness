from math import comb, gcd
def bareiss(M):
    M=[r[:] for r in M]; n=len(M); prev=1; sign=1
    for k in range(n-1):
        if M[k][k]==0:
            for i in range(k+1,n):
                if M[i][k]!=0: M[k],M[i]=M[i],M[k]; sign=-sign; break
            else: return 0
        for i in range(k+1,n):
            for j in range(k+1,n):
                M[i][j]=(M[i][j]*M[k][k]-M[i][k]*M[k][j])//prev
        prev=M[k][k]
    return sign*M[-1][-1]
f=[1]+[0]*16+[9]                     # descending coefficients
g=[comb(17,k) for k in range(18)]; g[17]+=9  # (x+1)^17+9 descending
N=34
S=[]
for i in range(17): S.append([0]*i+f+[0]*(16-i))
for i in range(17): S.append([0]*i+g+[0]*(16-i))
R=bareiss(S); print("Res =",R)
p=8936582237915716659950962253358945635793453256935559
print("p | R:",R%p==0, "cofactor:",R//p)
