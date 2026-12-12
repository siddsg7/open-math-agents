import itertools as it
from functools import lru_cache
def subsets(s):
 for i in range(len(s)+1):
  yield from it.combinations(s,i)
def connected(s,F):
 if not s:return False
 comp={next(iter(s))}
 while True:
  old=len(comp)
  for a,b in F:
   if a in comp or b in comp:comp.update([a,b])
  if len(comp)==old:return comp==set(s)
def direct(V,E,k):
 total=0
 for U in subsets(V):
  if not all(x in U or y in U for x,y in E):continue
  for F in subsets([e for e in E if set(e)<=set(U)]):
   if connected(U,F):
    total+=(-1)**(len(V)+1+len(F))*len(U)**k
 return total
def check(V,E,k):
 @lru_cache(None)
 def cc(F,r):
  s={r}
  for _ in V:
   for a,b in F:
    if a in s or b in s:s.update([a,b])
  return s
 def paths(I,i,t):
  if i==len(E):
   assert len(I)+1==len(V) and connected(V,I)
   return 1
  x,y=E[i]
  if y in cc(I,x):return 0
  H=I+E[i+1:]
  u=cc(H,t[0])
  keep=I+((x,y),)
  if len(u)==len(V):return paths(I,i+1,t)+paths(keep,i+1,t)
  if all(z in u for z in t):return 0
  return paths(keep,i+1,t)
 return sum(paths((),0,t) for t in it.product(V,repeat=k))
count=0
for n in range(1,5):
 V=range(n)
 for E in subsets(list(it.combinations(V,2))):
  if not connected(V,E):continue
  for k in range(1,5):
   a=direct(V,E,k)
   for order in [E,E[::-1]]:assert a==check(V,order,k),(V,E,k,a)
   count+=1
print('graph/exponent pairs',count)
for E in [((0,1),(1,2),(2,3)),((0,1),(0,2),(0,3)),((0,1),(1,2),(2,3),(3,0)),tuple(it.combinations(range(4),2))]:
 print('second Elser number',E,check(range(4),E,2))
