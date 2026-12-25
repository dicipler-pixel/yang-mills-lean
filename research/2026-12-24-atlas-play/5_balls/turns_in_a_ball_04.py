# SCRIPT: TURNS-IN-A-BALL-04
# The twin tree: the same six branches as TURNS of one ball instead of boosts (Two Trees: 1+-2i,1+-2j,1+-2k over root 5).
# One vertex, three loops; the frame carried round each loop comes home turned by phi. In the spin-j frame the walk is
# A_j = 2[cos(phi Jx)+cos(phi Jy)+cos(phi Jz)]. Top value 6 only for the frame that does not turn (j=0).
import numpy as np
def J(j):
    m=np.arange(j,-j-1,-1); d=len(m); Jz=np.diag(m).astype(complex); Jp=np.zeros((d,d),complex)
    for i in range(1,d): Jp[i-1,i]=np.sqrt(j*(j+1)-m[i]*(m[i]+1))
    return (Jp+Jp.conj().T)/2,(Jp-Jp.conj().T)/2j,Jz
eigs={}
def E(j):
    if j not in eigs: eigs[j]=[np.linalg.eigh(x) for x in J(j)]
    return eigs[j]
def A(j,phi): return 2*sum((U*np.cos(phi*w))@U.conj().T for w,U in E(j))
B=2*np.sqrt(5); ph=np.arccos(-3/5); G=2/3
print('2 sqrt5 =',B,' share of 6:',B/6,' sqrt(1-Gamma^2) at z=5:',np.sqrt(1-G*G))
js=np.arange(1,121)/2; mx=[]
for j in js: mx.append(np.abs(np.linalg.eigvalsh(A(j,ph))).max())
mx=np.array(mx); print('norm-5 turns, j=1/2..60: largest |value| over all j: %.6f at j=%s ; j=1/2 value %.6f = 6/sqrt5 %.6f'%(mx.max(),js[mx.argmax()],mx[0],6/np.sqrt(5)))
for a,b in ((1,5),(5,10),(10,20),(20,40),(40,60)): s=(js>=a)&(js<=b); print('  j in [%d,%d]: max %.6f  short of 2sqrt5 by %.6f'%(a,b,mx[s].max(),B-mx[s].max()))
ev=np.linalg.eigvalsh(A(60,ph)); q=5
print('  j=60 even moments of value/... <x^2>=%.4f (tree 6) <x^4>=%.4f (tree 66) <x^6>=%.4f (tree 876)'%(np.mean(ev**2),np.mean(ev**4),np.mean(ev**6)))
print('sweep of the turn angle: worst j in 1/2..20 and its value (integer and half-integer frames)')
js2=np.arange(1,41)/2; best=[]
phis=np.radians(np.arange(2,181,2.0)); res=[]
for p in phis:
    v=np.array([np.abs(np.linalg.eigvalsh(A(j,p))).max() for j in js2]); res.append((v.max(),js2[v.argmax()]))
res=np.array(res); o=res[:,0].argsort()
print('  best angles (deg, worst value, j):',[(round(float(np.degrees(phis[i])),1),round(float(res[i,0]),4),float(res[i,1])) for i in o[:8]])
print('  angles where a frame comes home exactly (value 6):',[(round(float(np.degrees(phis[i])),1),float(res[i,1])) for i in range(len(phis)) if res[i,0]>6-1e-6])
for d in (30,45,60,72,90,100,109.4712,120,126.8699,135,144,150,180): 
    v=np.array([np.abs(np.linalg.eigvalsh(A(j,np.radians(d)))).max() for j in js2]); print('  %8.4f deg worst %.5f at j=%s'%(d,v.max(),js2[v.argmax()]))
# the same tree cut off (leaves free) against the ball: slowest leftover, by size
print('cut tree (free leaves) of depth n: 6 - second value of (walk with leaves holding still)')
import scipy.sparse as sp, scipy.sparse.linalg as sla
for n in (2,3,4,5,6):
    par=[-1]; lvl=[0]; 
    for l in range(1,n+1):
        new=[(p) for p in lvl for _ in range(6 if l==1 else 5)]; ids=list(range(len(par),len(par)+len(new))); par+=new; lvl=ids
    N=len(par); i=np.arange(1,N); p=np.array(par[1:]); W=sp.coo_matrix((np.ones(N-1),(i,p)),(N,N)); W=W+W.T; D=np.asarray(W.sum(0)).ravel(); Lp=sp.diags(D)-W
    e=np.sort(sla.eigsh(Lp.tocsc(),k=3,sigma=-1e-3)[0]); 
    jn=(N-1)//2; jj=min(jn,60)
    print('  depth %d, N=%d nodes: slowest leftover %.3e | ball of turns: %.4f for every j tried'%(n,N,e[1],6-mx.max()))
