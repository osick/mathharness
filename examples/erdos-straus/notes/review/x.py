import sys
sys.path.insert(0,'code')
from search import represent
for n in range(2,20001):
    x,y,z=represent(n)
    assert min(x,y,z)>0 and 4*x*y*z==n*(y*z+x*z+x*y)
for n in range(2,301):
    ok=False
    for x in range(1,n+1):
        for y in range(x,2*n+1):
            d=4*x*y-n*x-n*y
            if d>0 and (n*x*y)%d==0: ok=True;break
        if ok:break
    assert ok,n
print("ok")
