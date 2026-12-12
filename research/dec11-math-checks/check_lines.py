from itertools import combinations, permutations, product
for n in range(1,7):
 pairs=list(combinations(range(1,n),2))
 perms=[(0,)+p for p in permutations(range(1,n))]
 seen=set()
 orders=[]
 for bits in product((1,-1),repeat=len(pairs)):
  a=[[1 for _ in range(n)] for _ in range(n)]
  for (i,j),v in zip(pairs,bits):a[i][j]=a[j][i]=v
  def signature(root):
   def at(i,j):return a[root][i]*a[root][j]*a[i][j]
   return min(tuple(at(p[i-1],p[j-1]) for i,j in pairs) for p in permutations([i for i in range(n) if i!=root]))
  key=signature(0)
  if key in seen:continue
  seen.add(key)
  if all(signature(p)==key for p in range(1,n)):
   orders.append(sum(1 for s in key if s<0))
 print(n,len(seen),len(orders),sorted(orders))
