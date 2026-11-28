"""Check all admissible mod-3 fiber types of a fourteen-point rank-six set."""
from itertools import combinations, permutations
from pathlib import Path
from time import monotonic
import sys, z3
from math import lcm
from fractions import Fraction

shapes=[(0,1,2,3,6),(0,1,2,4,7),(0,2,3,4,6),(0,2,4,5,8)]
def reflected(s): return tuple(s[-1]-x for x in reversed(s))
shapes=sorted(set(shapes+[reflected(s) for s in shapes]))
def canon(a,b):
    return min(tuple(sorted((a,b))),tuple(sorted((reflected(a),reflected(b)))))
pairs=sorted({canon(a,b) for a in shapes for b in shapes})
def solve(case):
    clock=monotonic()
    b,u,c,v,y=z3.Reals('b u c v y')
    if case==-1:
        A=tuple(range(8)); B=tuple(range(3)); extra=False
    else:
        A,B=pairs[case]; extra=True
    # Each set of four of rank three contains a triple in AP. Its fourth point
    # y can occur anywhere. The B and C step sizes are strictly positive.
    mat=[list(map(z3.RealVal,A)),[b+i*u for i in B],[c+i*v for i in range(3)]+([y] if extra else [])]
    xs=sum(mat,[]); colors=sum(([j]*len(f) for j,f in enumerate(mat)),[])
    slv=z3.SolverFor('QF_LRA')
    slv.add(u>0,v>0,z3.Distinct(xs));slv.set(timeout=40000)
    # Precompute the row support of every potentially genuine midpoint.
    triples=[]
    for e in combinations(range(14),3):
        if len({colors[i] for i in e})==2: continue
        mask=sum(1<<i for i in e)
        atoms=z3.simplify(z3.Or(*[xs[i]+xs[k]==2*xs[j] for i,j,k in [(e[0],e[1],e[2]),(e[0],e[2],e[1]),(e[1],e[0],e[2])]]))
        if not z3.is_false(atoms): triples.append((e,mask,atoms))
    submasks=[]
    for sub in combinations(range(14),7):
        mask=sum(1<<i for i in sub)
        edges=[idx for idx,(_,m,_) in enumerate(triples) if mask&m==m]
        if not any(z3.is_true(triples[i][2]) for i in edges):submasks.append((mask,edges))
    submasks.sort(key=lambda p:len(p[1]))
    seen=set()
    for roundno in range(3000):
        check=slv.check()
        if check!=z3.sat:
            print('case',case,A,B,check,'clauses',len(seen),'seconds',round(monotonic()-clock,2),flush=True)
            if check==z3.unsat:
                Path('work/fourteen-chart-'+str(case)+'.smt2').write_text('(set-logic QF_LRA)\n'+slv.to_smt2())
            return
        model=slv.model()
        rs=[model.eval(x) for x in xs]; den=lcm(*[r.denominator_as_long() for r in rs])
        point=[r.numerator_as_long()*(den//r.denominator_as_long()) for r in rs]
        active={idx for idx,((i,j,k),_,_) in enumerate(triples) if 2*point[i]==point[j]+point[k] or 2*point[j]==point[i]+point[k] or 2*point[k]==point[i]+point[j]}
        added=0
        for mask,edges in submasks:
            if active.isdisjoint(edges):
                assert mask not in seen
                seen.add(mask)
                slv.add(z3.Or(*[triples[i][2] for i in edges]))
                added+=1
                if added==12:break
        if added==0:
            print('model',case,den,point,flush=True);return
    raise RuntimeError('exhausted rounds')
if __name__=='__main__':
    for i in map(int,sys.argv[1:]):solve(i)
