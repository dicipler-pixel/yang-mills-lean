# SCRIPT: s6_effective
# constant swing of the 2D sheet alone: H/g2 = p^2/2 + |C1xC2|^2/(2x^2) + (1/x)(-kap)(|C1|^2+|C2|^2), x = g2 L; kap 0.155 from s4 (others' push), or 0
# scaled to rooms: C = s y, 1/(2 s^2) (p^2 + V4) with s^6 = x^2 ; tick = (1/(2 s^2)) * [levels of p^2 + V4 - 2 kap s^4/x * y^2]
import numpy as np
exec(open('s1_few_rooms.py').read())
def lev(nu,K,w=1.0):  # both-even sector, turning-free levels
    N=2; S=site(K,w,0); n=len(S[0]); r2=S[1][0]+S[1][1]+S[1][2]; T=S[0]-nu*r2; Q=S[1]
    def mv(v):
        v=v.reshape(n,n); o=T@v+v@T.T
        for a in range(3): o+=Q[a]@v@(Q[(a+1)%3]+Q[(a+2)%3]).T
        for c in (3,4,5): o-=2*Q[c]@v@Q[c].T
        return o.ravel()
    E,V=eigsh(LinearOperator((n*n,n*n),matvec=mv,dtype=float),k=8,which='SA',ncv=30); out=[]
    for m in np.argsort(E):
        v=V[:,m].reshape(n,n); L2=sum(((l@v+v@l.T)**2).sum() for l in S[2])
        if L2<.1: out.append((E[m],float((v*v.T).sum())))  # swap sign tells scalar/other
    return out
for x in (.2,.4,.6,.8,1.0,1.333):
    s4=x**(4/3); a=1/(2*x**(2/3)); r=[]
    for nu,K in ((0,8),(2*.155*s4/x,6),(2*.155*s4/x,8)):
        l=lev(nu,K); r.append(' '.join(f'{a*(e-l[0][0]):.3f}({p:+.0f})' for e,p in l[1:4]))
    print(f'x={x}: no push {r[0]} | with push K6 {r[1]} | K8 {r[2]}',flush=True)
