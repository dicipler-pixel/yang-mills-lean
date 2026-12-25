# SCRIPT: ROW-ON-A-BEAM-06
# A row of clocks, rates n*delta, all hung from one beam: H = D - i g vv^T, v=(1,...,1). The beam is lossy (g real), or springy (g -> i g).
# Endless row, exact: 1 + i g sum 1/(E - n delta) = 0  =>  tan(pi E/delta) = -i kappa, kappa = pi g/delta.
import numpy as np
d=1.0
print('kappa | middle clock: rate shift, loss, for N=21,101,401 | exact loss (d/pi) artanh(kappa or 1/kappa), shift 0 or 1/2')
for kap in (.1,.3,.5,2/3,.9,1/.9,1.5,2,1/.3,10):
    row=[]
    for N in (21,101,401):
        n=np.arange(N)-(N-1)/2; H=np.diag(n*d).astype(complex)-1j*kap*d/np.pi*np.ones((N,N)); E=np.linalg.eigvals(H)
        c=E[np.argsort(np.abs(E.real-(0.0 if kap<1 else .5))+ (E.imag<-3*N*kap*d/np.pi/4)*1e9)][0]; row.append((round(c.real,4),round(-c.imag,5)))
    k=kap if kap<1 else 1/kap; print('%.4f'%kap,row,'exact %.5f'%(d/np.pi*np.arctanh(k)),'shift',0 if kap<1 else .5)
print('springy beam (coupling g real, no loss): shift (d/pi) arctan kappa')
for kap in (.1,.5,1,2,10):
    N=401; n=np.arange(N)-200; E=np.linalg.eigvalsh(np.diag(n*d)+kap*d/np.pi*np.ones((N,N))); c=E[(E>=-1e-9)][0]; print('  %.2f shift N=401 %.5f exact %.5f'%(kap,c,np.arctan(kap)/np.pi))
print('beam that is both, g e^{i a}: E = -(i d/pi) artanh(kappa e^{i a}) -> check')
for a in (0.3,.8,1.2,1.5):
    for kap in(1.0,):
        N=801; n=np.arange(N)-400; E=np.linalg.eigvals(np.diag(n*d)-1j*kap*np.exp(1j*a)*d/np.pi*np.ones((N,N))); th=-1j/np.pi*np.arctanh(kap*np.exp(1j*a)); th=th if abs(th.real)<=.5 else th-np.sign(th.real); print('  a=%.1f'%a,'exact',np.round(th,5),'N=801',np.round(E[np.argmin(abs(E-th))],5))
print('add clocks to one beam: rates spread evenly over a fixed width 1, g=0.01 fixed, match expected at N = 1/(pi g) = %.1f'%(1/(np.pi*.01)))
for N in (4,8,16,24,28,30,32,34,36,40,64,128,512):
    n=(np.arange(N)-(N-1)/2)/N; E=np.linalg.eigvals(np.diag(n)-1j*.01*np.ones((N,N))); E=E[np.argsort(-E.imag)]; mid=E[np.argsort(abs(E.real))][:3]
    print('  N=%3d total loss %.3f | biggest one %.4f share %.3f | slowest three %s | loss of the most lossy / next %.2f'%(N,-E.imag.sum(),-E[-1].imag,E[-1].imag/E.imag.sum(),np.round(-E[:3].imag,6),E[-1].imag/E[-2].imag))
print('uneven rates (random), 60 rows of 101: kappa from mean spacing; mean loss of the middle clocks (typical = exp mean log)')
rng=np.random.default_rng(1)
for kap in (.3,.9,1.0,1/.9,1/.3):
    L=[]
    for _ in range(60):
        n=np.sort(rng.random(101)-.5)*101; E=np.linalg.eigvals(np.diag(n)-1j*kap/np.pi*np.ones((101,101))); m=E[abs(E.real)<25]; L+=list(-m.imag)
    L=np.array(L); print('  kappa %.3f typical %.4f mean %.4f'%(kap,np.exp(np.log(np.abs(L)+1e-15).mean()),L.mean()))
