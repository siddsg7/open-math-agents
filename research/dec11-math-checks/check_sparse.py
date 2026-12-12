"""Small exact test of the row iteration, Newton recurrence and two eligibility rules."""
from fractions import Fraction
def recover(rows):
    n=len(rows)
    traces=[0]*(n+1)
    for j in range(n):
        v=[int(i==j) for i in range(n)]
        for k in range(1,n+1):
            v=[sum(c*v[i] for i,c in row.items()) for row in rows]
            traces[k]+=v[j]
    coeffs=[1]
    for k in range(1,n+1):
        coeffs.append(-Fraction(sum(traces[k-i]*coeffs[i] for i in range(k)),k))
    return coeffs
def winners(xs,ok):
    pairs=[(y-x,i) for i,(x,y) in enumerate(zip(xs,xs[1:])) if ok(x) and ok(y)]
    return [i for d,i in pairs if d==max(z for z,_ in pairs)]
def test(rows,eigs):
    p=[1]
    for r in eigs:
        p=[x-y*r for x,y in zip(p+[0],[0]+p)]
    assert recover(rows)==p
    print(eigs,p,winners(eigs,lambda z:z>0),winners(eigs,lambda z:z!=0))
test([{0:3,1:2},{0:2,1:3},{},{3:1},{4:9}], [0,1,1,5,9])
test([{0:-5,1:4},{0:4,1:-5},{},{3:3,4:1},{3:1,4:3}], [-9,-1,0,2,4])
test([{0:1,1:-1},{0:-1,1:1}],[0,2])
test([],[])
