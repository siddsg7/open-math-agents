from itertools import product
def happy(world,choice):
    sent=(1,1,1)
    rec=(1,int(world==1)+int(choice==1),int(world==2)+int(choice==2))
    return sum(a==b==0 or min(a,b)>=1 for a,b in zip(sent,rec))
A=(1,2)
matrix=[[happy(w,i) for i in A] for w in A]
print(matrix)
for report in [(0,0),(0,1)]:
    allplans=max(min(happy(w,p[report[w-1]]) for w in A) for p in product(A,repeat=2))
    guaranteed=min(max(min(happy(w,i) for w in A if report[w-1]==r) for i in A) for r in set(report))
    print(report,allplans,guaranteed)
    assert allplans==guaranteed==len(set(report))+1
