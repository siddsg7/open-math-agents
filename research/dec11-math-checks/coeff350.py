from fractions import Fraction as F
from math import lcm,gcd
k=[0,25,26,51,52]
A=[[F(t**i) for i in k] if j==0 else [F(i*t**(i-1)) if i>0 else F(0) for i in k] for t in (1,2) for j in (0,1)]
for i in range(4):
 r=A[i]; A[i]=[a/r[i] for a in r]
 for j in range(4):
  if i!=j:A[j]=[a-A[j][i]*b for a,b in zip(A[j],A[i])]
q=[F(0)]*(k[-1]+1)
for i,n in enumerate(k):q[n]=-A[i][4] if i<4 else F(1)
den=lcm(*(a.denominator for a in q))
q=[int(a*den) for a in q]
print([q[i] for i in k])
for t in [1,1,2,2]:
 for i in range(len(q)-1,0,-1):q[i-1]+=q[i]*t
 assert not q[0]
 q=q[1:]
assert min(q)>0
print(len(q),min(q),q[:2],q[-2:])
