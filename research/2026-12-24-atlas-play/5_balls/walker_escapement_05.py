# SCRIPT: WALKER-ESCAPEMENT-05
# A walker on the tree, and the same walker with an escapement (a tooth once passed never comes back: no immediate return).
# On the tree: outward q/(q+1), back 1/(q+1). Then the tree is put in the ball with peel steps of size z.
import numpy as np
rng=np.random.default_rng(5)
for q in (2,3,5,7):
    G=(q-1)/(q+1); W=20000;T=2000; d=np.zeros(W)
    for t in range(T): d+=np.where((rng.random(W)<q/(q+1))|(d==0),1,-1)
    print('q=%d speed %.5f  Gamma %.5f | spread per step %.5f  1-Gamma^2 %.5f'%(q,d.mean()/T,G,d.var()/T,1-G*G))
S=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def lyap(z,axes,W=4000,T=4000,nb=True,burn=200):
    r=np.log(z); g=[]; 
    for a in axes:
        for s in(1,-1): g.append(np.cosh(r/2)*np.eye(2)+s*np.sinh(r/2)*S[a])
    g=np.array(g); n=len(g); inv=np.array([i^1 for i in range(n)])
    v=np.tile(np.array([1,.3+.2j]),(W,1)).astype(complex); v/=np.linalg.norm(v,axis=1)[:,None]; last=rng.integers(0,n,W); acc=np.zeros(W)
    for t in range(T+burn):
        if nb:
            c=rng.integers(0,n-1,W); c=c+(c>=inv[last])
        else: c=rng.integers(0,n,W)
        last=c; v=np.einsum('wij,wj->wi',g[c],v); m=np.linalg.norm(v,axis=1); v/=m[:,None]
        if t>=burn: acc+=2*np.log(m)
    x=acc/T; return x.mean(),x.std()/np.sqrt(W)
for nm,axes,dim in (('flat pair, 4 branches, rim is a circle (size 1)',(0,2),1),('three axes, 6 branches, rim is a sphere (size 2)',(0,1,2),2)):
    q=2*len(axes)-1; print(nm)
    for z in (1.5,2,2.5,3,3.5,4,5,3+2*np.sqrt(2),7,9,25,100):
        l,e=lyap(z,axes); print('  z=%.4f Gamma^2=%.4f  ball length per released tooth %.5f+-%.5f of ln z=%.4f (kept %.4f)  rim size ln q/length = %.4f'%(z,((z-1)/(z+1))**2,l,e,np.log(z),l/np.log(z),np.log(q)/l))
    l1,e1=lyap(5,axes,nb=False); l2,e2=lyap(5,axes); print('  at z=5 plain walker / escapement = %.5f +- %.5f, Gamma of the node (q=%d) = %.5f'%(l1/l2,l1/l2*np.hypot(e1/l1,e2/l2),q,(q-1)/(q+1)))
