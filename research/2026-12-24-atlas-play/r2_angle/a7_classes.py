# SCRIPT: a7_classes
# Knots toy 3: classes of trace 34 as cyclic L,R words, their hands; and the moved merge 2 + Var(ledger).
import numpy as np
def classes(tr):
    out=set();st=[((1,0,0,1),'')]
    while st:
        (a,b,c,d),w=st.pop()
        if w and a+d==tr and 'L' in w and 'R' in w: out.add(min(w[i:]+w[:i] for i in range(len(w))))
        if len(w)>tr: continue
        for m,(A) in (('R',(a,a+b,c,c+d)),('L',(a+b,b,c+d,d))):
            if A[0]+A[3]<=tr: st.append((A,w+m))
    return out
for tr in (34,123):
    C=classes(tr);h=sorted(w.count('R')-w.count('L') for w in C);print('trace',tr,'classes',len(C),'hands',h)
def word(M):  # hyperbolic positive matrix, peel columns
    a,b,c,d=M;w=''
    while (a,b,c,d)!=(1,0,0,1):
        if a>=c and b>=d: a,b=a-c,b-d;w+='R'
        else: c,d=c-a,d-b;w+='L'
    return w
w=word((17,24,12,17));print('Catalan block',w,'hand',w.count('R')-w.count('L'))
rng=np.random.default_rng(2)
def tr(T):
    A=np.eye(2)
    for t in T:A=np.array([[t,-1],[1,0]])@A
    return np.trace(A)
for n in (2,5,16,64):
    f=rng.standard_normal(n);f-=f.mean();S=np.cumsum(f);o=[]
    for e in (1e-1,1e-2,1e-3):
        lo,hi=0,3*e*e*S.var()+1e-12
        for _ in range(100):
            m=(lo+hi)/2
            if tr(2+e*f+m)<2:lo=m
            else:hi=m
        o.append(lo/(e*e*S.var()))
    print('period',n,'moved merge / Var at e=.1,.01,.001',np.round(o,5))
