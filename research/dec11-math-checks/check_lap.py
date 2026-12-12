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
matches=[e for e in itertools.combinations(edges,7) if samples(lap(e))==target]
def relabel(E,p):
 return tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in E))
perms=list(itertools.permutations(V))
assert all(moments(lap(e))==moments(A) for e in matches)
print('labelled',len(matches))
reps={}
for e in matches:
 sig=tuple(sorted(lap(e)[i][i] for i in V))
 reps.setdefault(sig,e)
for sig,e in reps.items():
 orbit={relabel(e,p) for p in perms}
 print(sig,e,lap(e),len(orbit))
 assert set(x for x in matches if tuple(sorted(lap(x)[i][i] for i in V))==sig)==orbit
