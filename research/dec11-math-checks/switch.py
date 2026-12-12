import itertools,collections,math
V=range(6)
edges=list(itertools.combinations(V,2))
def lap(E):
 M=[[0]*6 for _ in V]
 for i,j in E:
  M[i][j]=M[j][i]=-1
  M[i][i]+=1; M[j][j]+=1
 return M
def mul(A,B):
 return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def trace(M):return sum(M[i][i] for i in V)
def sq(M):return mul(M,M)
def moments(M):
 A=sq(M);C=mul(A,M)
 return trace(M),trace(A),trace(C),trace(sq(A)),trace(mul(A,C)),trace(sq(C))
def det(M,t):
 A=[[(t if i==j else 0)-M[i][j] for j in V]for i in V]
 denom=sign=1
 for i in range(5):
  if not A[i][i]:
   k=next((k for k in range(i+1,6) if A[k][i]),None)
   if k is None:return 0
   A[i],A[k]=A[k],A[i];sign=-sign
  for j in range(i+1,6):
   for k in range(i+1,6):
    A[j][k]=(A[i][i]*A[j][k]-A[j][i]*A[i][k])//denom
  denom=A[i][i]
 return sign*A[5][5]
E=[(0,5),(1,3),(1,4),(2,3),(2,4),(3,5),(4,5)]
A=lap(E)
samples=lambda M:tuple(det(M,t) for t in range(7))
target=samples(A)
print(target,A)
B=lap([(0,1),(0,2),(0,3),(0,4),(1,2),(3,5),(4,5)])
from fractions import Fraction as F
R=[[F((A[i][k] if j==l else 0)-(B[l][j] if i==k else 0)) for k in V for l in V] for i in V for j in V]
piv=[]
for j in range(36):
 i=len(piv)
 k=next((k for k in range(i,36) if R[k][j]),None)
 if k==None:continue
 R[k],R[i]=R[i],R[k]
 R[i]=[x/R[i][j] for x in R[i]]
 for k in range(36):
  if k!=i and R[k][j]:R[k]=[x-R[k][j]*y for x,y in zip(R[k],R[i])]
 piv.append(j)
free=[i for i in range(36) if i not in piv]
print(free,flush=True)
for vals in itertools.product([0,1,-1,2,-2],repeat=len(free)):
 if sum(v*v for v in vals)>8:continue
 x=[0]*36
 for j,v in zip(free,vals):x[j]=v
 for i,j in enumerate(piv):x[j]=-sum(R[i][k]*x[k] for k in free)
 if any(t.denominator!=1 for t in x):continue
 Q=[[int(x[6*i+j]) for j in V] for i in V]
 D=mul(Q,list(zip(*Q)))
 if D[0][0] and all(D[i][j]==(D[0][0] if i==j else 0) for i in V for j in V):
  print('Q',Q,D[0][0]);assert mul(A,Q)==mul(Q,B); break
else:
 raise AssertionError("No certificate found")
