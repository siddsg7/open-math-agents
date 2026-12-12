import itertools as it,collections,math
for side in [(1,1,1),(1,2,3),(2,2,2),(2,2,3)]:
 v=list(it.product(*map(range,side)))
 edges=[(i,j) for i,j in it.combinations(range(len(v)),2) if sum(abs(a-b) for a,b in zip(v[i],v[j]))==1]
 sym=set()
 for p in it.permutations(range(3)):
  if tuple(side[i] for i in p)!=side:continue
  for flips in it.product(range(2),repeat=3):
   sym.add(tuple(v.index(tuple((side[j]-1-x[p[j]] if flips[j] else x[p[j]]) for j in range(3))) for x in v))
 def expansion(pos,R,B,t):
  if R&B:return
  if pos==len(edges):
   cnt[bin(R).count("1"),bin(B).count("1"),t]+=1
   return
  i,j=edges[pos]
  expansion(pos+1,R,B,t)
  expansion(pos+1,R|1<<i,B|1<<j,t+1)
  expansion(pos+1,R|1<<j,B|1<<i,t+1)
 cnt=collections.Counter()
 if len(v)<=8:expansion(0,0,0,0)
 for k in range(len(v)+1):
  hist=collections.Counter()
  orbits=set()
  fixed=0
  for S in map(frozenset,it.combinations(range(len(v)),k)):
   hist[sum((i in S)!=(j in S) for i,j in edges)]+=1
   images=[tuple(sorted(g[i] for i in S)) for g in sym]
   orbits.add(min(images))
   fixed+=images.count(tuple(sorted(S)))
  assert len(orbits)*len(sym)==fixed
  if cnt:
   other=collections.Counter()
   for (r,b,t),mult in cnt.items():
    if r<=k:
     for j in range(t+1):
      other[j]+=mult*math.comb(len(v)-r-b,k-r)*math.comb(t,j)*(-1)**(t-j)
   assert all(hist[j]==other[j] for j in set(hist)|set(other))
  if k==len(v)//2:print(side,k,len(hist),len(orbits),sum(hist.values()))
