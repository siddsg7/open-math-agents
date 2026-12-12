from collections import Counter
from functools import lru_cache

def shapes(n, top):
 if n==0:
  yield ()
 for r in range(1,min(n,top)+1):
  for t in shapes(n-r,r):
   yield (r,)+t

@lru_cache(None)
def syt(shape):
 if not shape:return [()]
 out=[]
 for r,m in enumerate(shape):
  if r+1==len(shape) or shape[r+1]<m:
   s=shape[:r]+((m-1,) if m>1 else ())+shape[r+1:]
   out.extend(w+(r,) for w in syt(s))
 return out

def grow(shape):
 for i in range(len(shape)+1):
  if i==len(shape):
   yield i,shape+(1,)
  elif i==0 or shape[i-1]>shape[i]:
   yield i,shape[:i]+(shape[i]+1,)+shape[i+1:]

def insert(w):
 for j in range(len(w)+1):
  u=w[:j]+(0,)
  p=0
  for r in w[j:]:
   if r==p:
    p+=1
    u+=(p,)
   else:
    u+=(r,)
  yield p,u

def maj(w):return sum(i for i in range(1,len(w)) if w[i-1]<w[i])
total=count=0
for n in range(10):
 for s in shapes(n,n):
  count+=1
  lts=Counter((p,u) for p,t in grow(s) for u in syt(t))
  check=Counter()
  for w in syt(s):
   a=list(insert(w));check.update(a)
   assert sorted(maj(u) for p,u in a)==list(range(maj(w),maj(w)+n+1))
  assert check==lts
  total+=sum(lts.values())
  if s==(3,2):
   print(s,len(syt(s)),[sum(v for (p,u),v in lts.items() if p<2 and maj(u)%6==r) for r in range(6)])
  if s==(3,2,1):
   print(s,len(syt(s)),[sum(v for (p,u),v in lts.items() if p<3 and maj(u)%7==r) for r in range(7)])
print('partitions',count,'trials',total)
