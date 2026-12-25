# SCRIPT: s2_sheet2
# ticks from how world-line readings fade in time. odd = one room odd (x.x); turn = |L|=2 whole-sheet turning Q(k=0); turn_k = Q at longest wave; size = |x|^2 k=0
import numpy as np, ctypes, sys, time
L=ctypes.CDLL('./sheet_mc2.so'); D=ctypes.POINTER(ctypes.c_double)
L.run.argtypes=[ctypes.c_int]*3+[ctypes.c_double]*3+[ctypes.c_int]*4+[D,D]
def run(Lx,Ly,nt,e,h,R2,th,nb,per,seed):
    o=np.zeros((nb,4,nt)); s=np.zeros((nb,3)); a=L.run(Lx,Ly,nt,e,h,R2,th,nb,per,seed,o.ctypes.data_as(D),s.ctypes.data_as(D))
    n=s[:,2:3]; return o/n[:,:,None],s[:,:2]/n,a/1000
def eff(C,e,t):  # cosh effective tick from t-1,t,t+1
    r=(C[t-1]+C[t+1])/(2*C[t]); return np.arccosh(max(r,1))/e
def step(C,e,t,s): # coarser: t-s,t,t+s
    r=(C[t-s]+C[t+s])/(2*C[t]); return np.arccosh(max(r,1))/(e*s)
def report(tag,Lx,Ly,nt,e,h=0.,R2=0.,th=1500,nb=24,per=400,seed=1,ts=(8,12,16),s=4):
    t0=time.time(); o,sc,a=run(Lx,Ly,nt,e,h,R2,th,nb,per,seed); V=Lx*Ly
    def ana(idx):
        m=o[idx].mean(0); r=sc[idx].mean(0); m=m.copy(); m[3]-=V*r[0]**2
        return np.array([[step(m[c],e,t,s) for t in ts] for c in range(4)]+[[r[0],V*r[1],m[1][0]/r[0]**2]])
    f=ana(np.arange(nb)); j=np.array([ana(np.delete(np.arange(nb),i)) for i in range(nb)]); er=np.sqrt((nb-1)*j.var(0))
    q=lambda c:' '.join(f'{f[c][k]:.3f}({er[c][k]:.3f})' for k in range(3))
    print(f'{tag} {Lx}x{Ly} nt{nt} e{e} h{h} acc{a:.2f}\n   odd   {q(0)}\n   turn  {q(1)}\n   turn_k {q(2)}\n   size  {q(3)}\n   <x2>, V*(time-mean Q)^2, V*Q^2/<x2>^2: {q(4)}  {time.time()-t0:.0f}s',flush=True)
