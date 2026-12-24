# SCRIPT: reflection_test_2 (margins over pairs that are not their own mirror image)
# Exact diagonalisation (no truncation) of H = sum_e C_e + sum_f v(U_f), finite gauge group, open LX x LY box.
# KILL CONDITION (written before the run): any G(x,y;t)^2 > G(x,Tx;t) G(Ty,y;t) (1+1e-9), or any
# 2 V(x,y) < V(x,Tx)+V(Ty,y) - 1e-8 (V = sector bottom), or C_F s.t. mean energy of W != C_F R, kills the lemma.
# CONTROL: potential with a negative character coefficient. Link-cutting planes may fail; site planes must not.
import numpy as np, itertools, sys, time
def su2(kind):
    I=np.eye(2,dtype=complex); q=[1j*np.array([[0,1],[1,0]]),np.array([[0,1],[-1,0]],dtype=complex),1j*np.diag([1.,-1.])]
    L=[s*m for s in(1,-1) for m in [I]+q]
    if kind=='2T': L+=[(a*I+b*q[0]+c*q[1]+d*q[2])/2 for a,b,c,d in itertools.product((1,-1),repeat=4)]
    return np.array(L)
def cyc(n): return np.exp(2j*np.pi*np.arange(n)/n).reshape(n,1,1)
class Box:
    def __init__(s,rho,jump,v,LX,LY):
        s.rho=rho;n=len(rho);s.n=n;s.N=rho.shape[1];N=s.N
        idx=lambda M: np.argmin(np.abs(M[...,None,:,:]-rho).sum((-1,-2)),-1)
        s.mul=idx(np.einsum('aij,bjk->abik',rho,rho)); s.inv=idx(rho.conj().transpose(0,2,1)); s.e=int(idx(np.eye(N)))
        tr=np.einsum('aii->a',rho).real; s.j=jump(tr); s.CF=(s.j*(1-tr/N)).sum()
        S=[(x,y) for y in range(LY+1) for x in range(LX+1)]; s.S=S; si={p:i for i,p in enumerate(S)}; s.si=si
        E=[(si[x,y],si[x+1,y]) for y in range(LY+1) for x in range(LX)]+[(si[x,y],si[x,y+1]) for x in range(LX+1) for y in range(LY)]
        ei={p:i for i,p in enumerate(E)}
        # tree: all rows horizontal + rungs at x=0
        tree=[ei[si[x,y],si[x+1,y]] for y in range(LY+1) for x in range(LX)]+[ei[si[0,y],si[0,y+1]] for y in range(LY)]
        free=[i for i in range(len(E)) if i not in tree]; P=len(free); s.M=n**P; M=s.M
        h=np.array(np.unravel_index(np.arange(M),(n,)*P)); full=np.full((len(E),M),s.e); full[free]=h
        mul,inv=s.mul,s.inv
        pot=np.zeros(M)
        for x in range(LX):
            for y in range(LY):
                a=mul[full[ei[si[x,y],si[x+1,y]]],full[ei[si[x+1,y],si[x+1,y+1]]]]
                b=mul[full[ei[si[x,y],si[x,y+1]]],full[ei[si[x,y+1],si[x+1,y+1]]]]
                pot+=v(tr[mul[a,inv[b]]])
        s.pot=pot; order=[ei[si[0,y],si[0,y+1]] for y in range(LY)]+[ei[si[x,y],si[x+1,y]] for y in range(LY+1) for x in range(LX)]
        s.moves=[]
        for e in range(len(E)):
            for g in np.nonzero(s.j)[0]:
                U=full.copy(); U[e]=mul[g,U[e]]; G=np.full((len(S),M),s.e)
                for t in order: u,w=E[t]; G[w]=mul[G[u],U[t]]
                k=[mul[mul[G[E[f][0]],U[f]],inv[G[E[f][1]]]] for f in free]
                s.moves.append((s.j[g],np.ravel_multi_index(k,(n,)*P),G))
        s.glob=[np.ravel_multi_index([mul[mul[g,h[f]],inv[g]] for f in range(P)],(n,)*P) for g in range(n)]
        w,V=s.eig(None); s.E0=w[0]; psi=V[:,0]; s.psi=psi*np.sign(psi[0].real+0) if abs(psi[0].imag)<1e-9 else psi*abs(psi[0])/psi[0]
        s.cache={}
    def eig(s,ch):
        M=s.M; N=s.N; D=1 if ch is None else N*N; n=s.n; r=np.arange(M)
        H=np.zeros((M*D,M*D),complex); d=s.pot+sum(m[0] for m in s.moves)
        H[np.arange(M*D),np.arange(M*D)]=np.repeat(d,D)
        for c,k,G in s.moves:                         # f(U)=rho(gx)^+ f(U') rho(gy)
            if ch is None: H[r,k]-=c; continue
            B=np.einsum('mki,mlj->mijkl',s.rho[G[ch[0]]].conj(),s.rho[G[ch[1]]]).reshape(M,D,D)
            for a in range(D):
                for b in range(D): H[r*D+a,k*D+b]-=c*B[:,a,b]
        assert abs(H-H.conj().T).max()<1e-10
        Pj=np.zeros_like(H)                           # residual constant gauge change
        for g in range(n):
            B=np.eye(1) if ch is None else np.einsum('ki,lj->ijkl',s.rho[g].conj(),s.rho[g]).reshape(D,D)
            for a in range(D):
                for b in range(D): Pj[r*D+a,s.glob[g]*D+b]+=B[a,b]/n
        assert abs(Pj@H-H@Pj).max()<1e-9
        w,V=np.linalg.eigh(Pj); Q=V[:,w>.5]; w2,V2=np.linalg.eigh(Q.conj().T@H@Q)
        return w2,Q@V2
    def sector(s,x,y):
        if (x,y) not in s.cache:
            w,V=s.eig((s.si[x],s.si[y])); w=w-s.E0
            f=np.kron(s.psi,np.eye(s.N).reshape(-1))/np.sqrt(s.N) # straight horizontal line = identity in this gauge
            s.cache[x,y]=(w,abs(V.conj().T@f)**2 if x[1]==y[1] else None)
        return s.cache[x,y]
def run(name,rho,jump,v,LX,LY,offaxis=True):
    t0=time.time(); b=Box(rho,jump,v,LX,LY); ts=[.05,.3,1,3,10,30]
    worst={'site':[9.,9.],'link':[9.,9.]}; mean=0; cnt=0; vw=0
    for c2 in range(LX,LX+1):       # the one mirror of the box, 2c = LX
        T=lambda p:(c2-p[0],p[1]); typ='site' if c2%2==0 else 'link'
        for x0 in range(0,c2//2+1):
            for x1 in range((c2+1)//2,LX+1):
                for y in range(LY+1):
                  for yy in (range(LY+1) if offaxis else [y]):
                    X,Y=(x0,y),(x1,yy); m,p,q=b.sector(X,Y),b.sector(X,T(X)),b.sector(T(Y),Y); cnt+=1
                    if X!=T(Y): worst[typ][1]=min(worst[typ][1],2*m[0][0]-p[0][0]-q[0][0])
                    if y==yy and X!=T(Y):
                        mean=max(mean,abs(m[1]@m[0]-b.CF*(x1-x0)),abs(m[1].sum()-1)); vw=max(vw,m[0][m[1]>1e-12][0]-m[0][0])
                        for t in ts:
                            F=[-np.log(k[1]@np.exp(-t*(k[0]-k[0][0])))+t*k[0][0] for k in(m,p,q)]
                            worst[typ][0]=min(worst[typ][0],2*F[0]-F[1]-F[2])
    r=worst['site' if LX%2==0 else 'link']
    ax=[round(float(b.sector((0,0),(R,0))[0][0]),6) for R in range(LX+1)]
    print(f"{name:26s} {LX}x{LY} {'site' if LX%2==0 else 'link'} pairs {cnt:3d} | min 2F(x,y)-F-F {r[0]:+.2e} | min 2V-V-V {r[1]:+.2e} | norm/mean err {mean:.1e} | V_W-V {vw:.1e} | V(0..R)={ax} C_F={b.CF:.3f} [{time.time()-t0:.0f}s]",flush=True)
Q8=su2('Q8');T2=su2('2T')
jQ=lambda tr:(abs(tr)<1e-9)/8.; jT=lambda tr:(abs(tr-1)<1e-9)*3/16.
wil=lambda N,l:(lambda tr:l*(N-tr))
