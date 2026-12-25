# SCRIPT: round_and_out
# Marks on a circle. eps_ab = +1 if going out (a to b, a<b) is the short way round, -1 if long.
# Odd triples = triangles holding the centre. D = fewest long pairs over every re-signing of the marks.
exec(open('../6_rulers/f2_complete_search.py').read())
import numpy as np, itertools
def twograph(marks,v):
    marks=sorted(marks); k=len(marks)
    S=np.ones((k,k)); np.fill_diagonal(S,0)
    for i in range(k):
        for j in range(i+1,k):
            d=(marks[j]-marks[i])%v
            if d>v/2: S[i,j]=S[j,i]=-1
    return S
def NandD(S,pairs,P):
    k=len(S); N=round((k*(k-1)*(k-2)/6-np.trace(S@S@S)/6)/2)
    D=round((len(pairs)-float((P@np.array([S[i,j] for i,j in pairs],np.float32)).max()))/2)
    stars=[sum(1 for a,b in itertools.combinations(range(k),2) if x not in (a,b) and S[x,a]*S[x,b]*S[a,b]<0) for x in range(k)]
    return N,D,stars
# 1) planar difference sets (every round difference used once)
sets={2:(7,[0,1,3]),3:(13,[0,1,3,9]),4:(21,[0,1,4,14,16]),5:(31,[0,1,3,8,12,18]),7:(57,[0,1,3,13,32,36,43,52]),8:(73,[0,1,3,7,15,31,36,54,63]),9:(91,[0,1,3,9,27,49,56,61,77,81]),11:(133,[0,1,3,12,20,34,38,81,88,94,104,109])}
for q,(v,m) in sets.items():
    diffs=sorted((a-b)%v for a in m for b in m if a!=b); assert diffs==list(range(1,v)),q
    k=len(m); pairs,P=setup(k)
    res=set()
    for mult in range(1,v):
        if np.gcd(mult,v)>1: continue
        res.add(NandD(twograph([(mult*x)%v for x in m],v),pairs,P)[:2])
    N,D,st=NandD(twograph(m,v),pairs,P)
    longs=[sum(1 for a,b in itertools.combinations(sorted((x-c)%v for x in m),2) if b-a>v/2) for c in range(v)]
    print('q=%d marks=%d v=%d  as written: N=%d D=%d N/D=%s k/3=%.3f | long pairs over every cut: %d..%d | over all multipliers N in %s D in %s'%(q,k,v,N,D,('%.3f'%(N/D)) if D else 'none',k/3,min(longs),max(longs),sorted({r[0] for r in res}),sorted({r[1] for r in res})))
# 2) every circle two-graph on 16 = odd polygon with multiplicities
def comps(n,m):
    for c in itertools.combinations(range(1,n),m-1):
        yield tuple(b-a for a,b in zip((0,)+c,c+(n,)))
pairs,P=setup(16); seen=set(); best=(99,); eq=[]; cnt=0
for m in range(3,16,2):
    for q in comps(16,m):
        key=min(min(r[i:]+r[:i] for i in range(m)) for r in (q,q[::-1]))
        if key in seen: continue
        seen.add(key); cnt+=1
        marks=sum([[i]*s for i,s in enumerate(key)],[])
        S=np.ones((16,16)); np.fill_diagonal(S,0)
        for a,b in pairs:
            if (marks[b]-marks[a])%m > m/2: S[a,b]=S[b,a]=-1
        N,D,st=NandD(S,pairs,P)
        if D and N/D<best[0]-1e-12: best=(N/D,N,D,key,min(st),sorted(st))
print('circle two-graphs on 16 checked:',cnt,' best N/D = %d/%d = %.5f  multiplicities %s'%(best[1],best[2],best[0],best[3]))
print('   star costs:',best[5],' D:',best[2])
