# SCRIPT: l2_echo.py
# Endless kicked row of two-level rooms. Kept part P = readings of width <= r. Left out Q = wider readings.
# M = P U P. Its largest |eigenvalue| gives the slowest decay that the row makes for itself. tick = -ln|lam|.
import numpy as np, sys, time
from scipy.sparse.linalg import eigs, LinearOperator
from scipy.linalg import expm
S=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
def sup(U,bs,n): return np.array([[np.trace(a.conj().T@U.conj().T@b@U).real/n for b in bs] for a in bs])
def make(J,hx,hz,r,k,g=0.):
    R=sup(expm(-1j*(hx*S[1]+hz*S[3])),S,2)*np.array([1]+[np.exp(-g)]*3)[None,:]
    two=[np.kron(a,b) for a in S for b in S]; W=sup(expm(-1j*J*np.kron(S[3],S[3])),two,4)
    n=r+2; dim=3*4**(r-1); ph=np.exp(1j*k)
    def mv(v):
        T=np.zeros((4,)+(4,)*r+(4,),complex); T[(0,slice(1,None))+(slice(None),)*(r-1)+(0,)]=np.asarray(v).reshape((3,)+(4,)*(r-1))
        for b in range(n-1):
            T=(W@T.reshape(4**b,16,-1).transpose(1,0,2).reshape(16,-1)).reshape(16,4**b,-1).transpose(1,0,2)
        for b in range(n): T=(R@T.reshape(4**b,4,-1).transpose(1,0,2).reshape(4,-1)).reshape(4,4**b,-1).transpose(1,0,2)
        T=T.reshape(4,-1); out=np.zeros((4,4**(r-1)),complex); F=T.reshape(-1)
        for p in range(n):
            ln=n-p; G=F[:4**ln]              # first p rooms empty
            if ln>r: G=G.reshape(4**r,-1)[:,0]; H=G.reshape(4,-1); out[1:]+=ph**(p-1)*H[1:]
            else: 
                H=G.reshape(4,-1); st=4**(r-ln); out[1:,::st]+=ph**(p-1)*H[1:]
        return out[1:].reshape(-1)
    return LinearOperator((dim,dim),matvec=mv,dtype=complex)
def top(*a,**kw):
    A=make(*a,**kw); w=eigs(A,3,which='LM',ncv=24,tol=1e-6,maxiter=400,return_eigenvectors=False); w=w[np.argsort(-abs(w))]; return w
if __name__=='__main__':
    t=time.time()
    print('control: field tilt 0 (countable, solvable): expect lam=1')
    for r in (3,4,5): print(r,np.abs(top(.7,.9,0.,r,0.)))
    print('TILTED: J .7 hx .9 hz .8, by width r and turn k')
    for r in (2,3,4,5,6,7,8):
        print(r,[round(-np.log(abs(top(.7,.9,.8,r,k)[0])),5) for k in ((0,np.pi/4,np.pi/2,np.pi) if r<8 else (0,np.pi))],round(time.time()-t,1),flush=True)
    print('leak g by hand in every room, r=6, k=0:',[ (g,round(-np.log(abs(top(.7,.9,.8,6,0.,g)[0])),5)) for g in (0,.001,.01,.03,.1)])
    print('gentle kicks s*(.7,.9,.8), k=0 and pi/4: energy nearly kept')
    for s in (1,.7,.5,.3):
        print(s,[[round(-np.log(abs(top(.7*s,.9*s,.8*s,r,k)[0])),6) for r in (4,5,6,7)] for k in (0,np.pi/4)],round(time.time()-t,1),flush=True)
