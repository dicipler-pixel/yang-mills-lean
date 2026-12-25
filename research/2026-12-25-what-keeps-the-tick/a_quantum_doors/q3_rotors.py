# SCRIPT: q3_rotors.py
# Quantum rotor rooms by the transfer matrix in time (time made of steps, doors only in space).
# tick of a channel = decay rate per time step of its slowest slice average. 20 blocks, jackknife error.
# For each arrow part a (x,y,z) the slice average carries the slowest wave its doors allow.
import subprocess,sys,numpy as np
from scipy.optimize import brentq
HERE='../a_quantum_doors/'
def build(): subprocess.run(['gcc','-O3','-march=native','-ffast-math','-o','/tmp/rot',HERE+'rot.c','-lm'],check=True)
def run(A,B,L,T,be,a,b,l,sw=6000,seed=1):
    o=subprocess.run(['/tmp/rot',*map(str,(A,B,L,T,be,a,b,l,sw,seed))],capture_output=True,text=True).stdout
    R={}
    for ln in o.splitlines():
        p=ln.split('|');R[p[0][1]]=np.array([[float(x) for x in q.split()] for q in p[1:]])
    return R
def meff(c,t1,t2,T):
    r=c[t1]/c[t2]
    if not np.isfinite(r) or r<=1: return 0.
    f=lambda m:np.cosh(m*(T/2-t1))/np.cosh(m*(T/2-t2))-r
    try:return brentq(f,1e-7,20)
    except Exception:return np.nan
def tick(c,T):
    m=c.mean(0);n=len(c)
    # window: from where the signal has fallen by e to where it has fallen by about 8, at least 1 step long
    t1=next((t for t in range(T//2) if m[t]<.5*m[0]),T//8); t1=max(t1,1)
    t2=next((t for t in range(t1+1,T//2) if m[t]<.12*m[0]),T//2-1)
    f=lambda q:meff(q,t1,t2,T)
    J=[f((m*n-c[i])/(n-1)) for i in range(n)]
    return f(m),np.sqrt((n-1)*np.var(J)),t1,t2
def show(tag,*a,**k):
    R=run(*a,**k);T=a[3];s=[]
    for ch in 'xyz':
        m,e,t1,t2=tick(R[ch],T);s.append('%s %.4f(%.4f)'%(ch,m,e))
    print(tag,'W%dx%d L%d T%d beta %.2f doors %s,%s long %s |'%a[:8],'  '.join(s),flush=True)
if __name__=='__main__':
    build();w=sys.argv[1]
    if w=='check':   # one room alone in time: rate -log(coth b - 1/b) exact
        b=1.2;print('one room, exact',-np.log(1/np.tanh(b)-1/b));show('check',1,1,1,32,b,'1','1','1',sw=40000)
    if w=='rows':
        for W in (1,2,3,4,5):
            for d in '1z': 
                if W==1 and d=='z':continue
                for L in (16,32): show('row',W,1,L,64,.8,d,'1','1')
    if w=='long':
        for W in (2,3):
            for d,l in ('1z','zz','zx'):
                for L in (8,16,32): show('long',W,1,L,64,.8,d,'1',l)
    if w=='weak':
        for W in (2,4,6,8):
            for d,l in ('11','z1','zx'): show('weak',W,1,24,32,.6,d,'1',l)
    if w=='tube':
        for W in (2,3):
            for a,b in ('11','z1','zz','zx'):
                for L in (8,16,32): show('tube',W,W,L,48,.5,a,b,'1',sw=3000)
