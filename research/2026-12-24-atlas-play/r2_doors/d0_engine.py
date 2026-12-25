# SCRIPT: d0_engine.py
# AI-assisted (Claude). Own engine: a room is a unit 3-vector n (Bloch vector of its projector).
# |P - U Q U*|^2 = 1 - n.(R m) = (1/2)|n - R m|^2.  A door is (i, j, R).
import numpy as np, scipy.sparse as sp
from scipy.optimize import minimize
from scipy.sparse.linalg import eigsh
I3=np.eye(3)
def half(axis):
    a=np.array(axis,float); a/=np.linalg.norm(a); return 2*np.outer(a,a)-I3
RZ=half([0,0,1]); RX=half([1,0,0]); RY=half([0,1,0])
def sheet(kind,Lx,Ly,A=RZ,B=RX):
    """square, tri (extra door along (1,1)), hex (two rooms a cell). A closes x, B closes y."""
    I=[];J=[];R=[]
    def add(i,x,y,off=0,m=1):
        rot=I3
        if x>=Lx: rot=rot@A
        if x<0: rot=rot@A.T
        if y>=Ly: rot=rot@B
        if y<0: rot=rot@B.T
        I.append(i);J.append(m*((x%Lx)*Ly+(y%Ly))+off);R.append(rot)
    for x in range(Lx):
        for y in range(Ly):
            s=x*Ly+y
            if kind in('square','tri'):
                add(s,x+1,y);add(s,x,y+1)
                if kind=='tri': add(s,x+1,y+1)
            else:
                add(2*s,x,y,1,2);add(2*s,x-1,y,1,2);add(2*s,x,y-1,1,2)
    N=Lx*Ly*(2 if kind=='hex' else 1)
    return N,np.array(I),np.array(J),np.array(R)
def K_of(g,w=None):
    N,I,J,R=g; w=np.ones(len(I)) if w is None else w
    # E = 1/2 n^T K n
    r=[];c=[];v=[]
    a=np.arange(3)
    d=np.zeros(N);np.add.at(d,I,w);np.add.at(d,J,w)
    ii=(3*I[:,None,None]+a[None,:,None])*np.ones((1,1,3),int); jj=(3*J[:,None,None]+a[None,None,:])*np.ones((1,3,1),int)
    M=sp.coo_matrix(((-w[:,None,None]*R).ravel(),(ii.ravel(),jj.ravel())),shape=(3*N,3*N)).tocsr()
    return (M+M.T+sp.diags(np.repeat(d,3))).tocsr()
def relax(g,n0,w=None,it=20000):
    K=K_of(g,w);N=g[0]
    def f(v):
        v=v.reshape(N,3);r=np.linalg.norm(v,axis=1)[:,None];n=v/r
        Kn=(K@n.ravel()).reshape(N,3);E=.5*np.sum(n*Kn)
        G=(Kn-np.sum(n*Kn,1)[:,None]*n)/r
        return E,G.ravel()
    v=n0/np.linalg.norm(n0,axis=1)[:,None]
    for _ in range(4):
        o=minimize(f,v.ravel(),jac=True,method='L-BFGS-B',options=dict(maxiter=it,maxfun=2*it,ftol=1e-16,gtol=1e-9,maxcor=20))
        v=o.x.reshape(N,3);v/=np.linalg.norm(v,axis=1)[:,None]
    return o.fun,v,np.abs(o.jac).max()
def floor(g,starts=5,seed=0):
    rng=np.random.default_rng(seed);out=[relax(g,rng.normal(size=(g[0],3))) for _ in range(starts)]
    out.sort(key=lambda t:t[0]);return out
def hessian(g,n):
    K=K_of(g);N=g[0];l=np.sum(n*(K@n.ravel()).reshape(N,3),1)
    t=np.where(np.abs(n[:,:1])<.7,np.array([[1.,0,0]]),np.array([[0,1.,0]]))
    e1=np.cross(n,t);e1/=np.linalg.norm(e1,axis=1)[:,None];e2=np.cross(n,e1)
    r=np.repeat(np.arange(3*N),2);c=(2*np.repeat(np.arange(N),3)[:,None]+np.array([[0,1]])).ravel()
    T=sp.csr_matrix((np.stack([e1,e2],-1).ravel(),(r,c)),shape=(3*N,2*N))
    return (T.T@(K-sp.diags(np.repeat(l,3)))@T).tocsc()
def ticks(g,n,k=8):
    """ squared ticks of  n'' = - grad E  on the spheres"""
    H=hessian(g,n)
    if H.shape[0]<900: return np.sort(np.linalg.eigvalsh(H.toarray()))[:k]
    return np.sort(eigsh(H,k=k,sigma=-1e-5,which='LM',return_eigenvectors=False))
def spinor(n):
    th=np.arccos(np.clip(n[...,2],-1,1));ph=np.arctan2(n[...,1],n[...,0])
    return np.stack([np.cos(th/2)+0j,np.sin(th/2)*np.exp(1j*ph)],-1)
