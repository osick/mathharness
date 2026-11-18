import random
from math import comb, gcd
p=8936582237915716659950962253358945635793453256935559
def trim(a):
    while a and a[-1]%p==0: a.pop()
    return a
def pmod(a,b):  # ascending coeffs
    a=a[:]; inv=pow(b[-1],-1,p)
    while len(a)>=len(b):
        c=a[-1]*inv%p; s=len(a)-len(b)
        for i in range(len(b)): a[s+i]=(a[s+i]-c*b[i])%p
        a=trim(a)
    return a
f=[9]+[0]*16+[1]
g=[comb(17,k)%p for k in range(18)]; g[0]+=9
a,b=f,g
while b: a,b=b,pmod(a,b)
inv=pow(a[-1],-1,p); a=[c*inv%p for c in a]
print("gcd degree",len(a)-1, a)
r=(-a[0])%p; print("root r =",r)
print(pow(r,17,p)==p-9, pow(r+1,17,p)==p-9)
# Miller-Rabin
def mr(n,k=40):
    d=n-1;s=0
    while d%2==0:d//=2;s+=1
    for _ in range(k):
        x=pow(random.randrange(2,n-1),d,n)
        if x in(1,n-1):continue
        for _ in range(s-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
print("p prob prime",mr(p))
# factor p-1
def rho(n):
    if n%2==0:return 2
    while True:
        c=random.randrange(1,n);x=y=random.randrange(n);d=1
        while d==1:
            x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=gcd(abs(x-y),n)
        if d!=n:return d
def fac(n,out):
    if n==1:return
    if mr(n):out.append(n);return
    for q in range(2,10**5):
        if n%q==0: out.append(q); fac(n//q,out); return
    d=rho(n);fac(d,out);fac(n//d,out)
F=[];fac(p-1,F);print("p-1 factors",sorted(F))
