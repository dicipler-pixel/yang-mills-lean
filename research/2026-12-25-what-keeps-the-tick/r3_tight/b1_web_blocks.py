# SCRIPT: b1_web_blocks.py
# Tight web rebuilt from the group law, one central character at a time. Own code, no look at lane g's scripts.
# A triangle = group element g. A door of type i = coset g H_i. up-part D D^T = q (P_1+P_2+P_3), P_i = average over H_i.
import numpy as np, itertools, sys
import scipy.sparse as sp, scipy.sparse.linalg as sla
def blocks2(q,al,be,ga):
    # functions on (x,y,z); degree-2 layer replaced by the character w^(al*A32+be*A13+ga*A21)
    w=np.exp(2j*np.pi/q); N=q**3
    idx=lambda x,y,z:(x%q)*q*q+(y%q)*q+z%q
    P=[np.zeros((N,N),complex) for _ in range(3)]
    for x in range(q):
        for y in range(q):
            for z in range(q):
                i=idx(x,y,z)
                for a in range(q):
                    P[0][i,idx(x+a,y,z)]+=w**((al*a*z)%q)/q
                    P[1][i,idx(x,y+a,z)]+=w**((be*a*x)%q)/q
                    P[2][i,idx(x,y,z+a)]+=w**((ga*a*y)%q)/q
    return P
for q in [3,5,7,11]:
    nonsq=next(a for a in range(2,q) if pow(a,(q-1)//2,q)==q-1)
    print('q=',q,'q-2sqrt q=',q-2*q**.5)
    for ch in [(0,0,0),(1,0,0),(1,1,0),(1,1,1),(nonsq,1,1)]:
        P=blocks2(q,*ch)
        e=np.linalg.eigvalsh(q*(P[0]+P[1]+P[2]))
        nz=e[e>1e-8]
        u,c=np.unique(np.round(nz,6),return_counts=True)
        print('  char',ch,'zeros',(e<=1e-8).sum(),'levels',list(zip(u[:4],c[:4])),flush=True)
        if all(ch):
            # reading: level = q + 2 sqrt q cos(phi); print 3 phi in units of a turn
            c3=(u-q)/(2*q**.5); ph=np.degrees(np.arccos(np.clip(-c3,-1,1)))*3
            print('     3*phi (deg) with level = q-2sqrt q cos phi:',np.round(ph[:6],4), ' in 360/q units minus quarter turns:',[(round(((p-90*m)*q/360),3)) for p in ph[:3] for m in (0,1)])
        if q==11 and ch==(1,1,0): pass
