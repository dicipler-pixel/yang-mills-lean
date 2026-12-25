# SCRIPT: l2c_echo.py   (fast version of l2_echo.py; same map, hot loop in echo.c)
import numpy as np, ctypes, time, sys
from scipy.sparse.linalg import eigs, LinearOperator
from scipy.linalg import expm
from l2_echo import S,sup,top
lib=ctypes.CDLL('../b_leak/echo.so')
P=lambda a:a.ctypes.data_as(ctypes.c_void_p)
def make(J,hx,hz,r,k,g=0.):
    R=sup(expm(-1j*(hx*S[1]+hz*S[3])),S,2)*np.array([1]+[np.exp(-g)]*3)[None,:]; R=np.ascontiguousarray(R)
    two=[np.kron(a,b) for a in S for b in S]; W=sup(expm(-1j*J*np.kron(S[3],S[3])),two,4); W[abs(W)<1e-13]=0
    i,j=np.nonzero(W); w=np.ascontiguousarray(W[i,j]); i=i.astype(np.int32); j=j.astype(np.int32)
    N=4**(r+2); T=np.zeros(N,complex); Q=np.zeros(N,complex); dim=3*4**(r-1)
    def mv(v):
        v=np.ascontiguousarray(v,dtype=complex).ravel(); o=np.zeros(dim,complex)
        lib.kick(r,P(R),len(w),P(i),P(j),P(w),ctypes.c_double(np.cos(k)),ctypes.c_double(np.sin(k)),P(v),P(o),P(T),P(Q)); return o
    return LinearOperator((dim,dim),matvec=mv,dtype=complex)
def tk(*a,**kw):
    w=eigs(make(*a,**kw),1,which='LM',ncv=12,tol=1e-4,maxiter=300,return_eigenvectors=False); return round(float(-np.log(abs(w[0]))),5)
if __name__=='__main__':
    t=time.time(); print('check against slow version r=4 k=pi/4', tk(.7,.9,.8,4,np.pi/4), -np.log(abs(top(.7,.9,.8,4,np.pi/4)[0])))
    for r in range(3,10):
        print('A strong tilt .7 .9 .8  r',r,[tk(.7,.9,.8,r,k) for k in ((0,np.pi/4,np.pi/2,np.pi) if r<9 else (0,))],round(time.time()-t),flush=True)
    print('leak g by hand in every room, r=4 and r=7, k=0')
    for g in (0,.001,.01,.03,.1,.3): print(g,tk(.7,.9,.8,4,0.,g),tk(.7,.9,.8,7,0.,g),flush=True)
    print('no tilt (solvable): r 3..7',[tk(.7,.9,0.,r,0.) for r in range(3,8)])
    print('gentler kicks s*(.7,.9,.8): widths 4..8, k=0 then pi/4')
    for s in (.8,.6,.4,.2): print(s,[tk(.7*s,.9*s,.8*s,r,0.) for r in range(4,8)],[tk(.7*s,.9*s,.8*s,r,np.pi/4) for r in range(4,8)],round(time.time()-t),flush=True)
