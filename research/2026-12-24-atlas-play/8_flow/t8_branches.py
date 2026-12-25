# SCRIPT: t8_branches.py
# Follow the flux branch down from beta = 90 and compare with the climbing branch and with 4 beta. Is departure = 4 E- for any smooth field?
import sys; sys.path.insert(0,'../8_flow')
from doors import *
from t5_tilt_H import H
C,S=clock_shift(2); door=lambda b:np.cos(np.radians(b))*C+np.sin(np.radians(b))*S
vec=lambda P:np.linalg.eigh(P)[1][...,1:]
res={}
for L in (16,32,64):
    e,P=solve((L,L),2,1,(C,S),seed=0 if L<64 else 1,maxiter=8000)
    for b in (90,80,70,60,50,45,40,35,30,25,20,15,10):
        e,P=solve((L,L),2,1,(C,door(b)),V0=vec(P),maxiter=8000)
        s=abs(face_flux(P,(C,door(b))).sum()/(2*np.pi)); res[L,b]=e
        if L==64: print('beta',b,'flux branch at 16,32,64:',*['%.4f'%res[l,b] for l in (16,32,64)],'extrap %.4f'%((4*res[64,b]-res[32,b])/3),'4 beta %.4f'%(4*np.radians(b)),flush=True)
for L in (12,24,36):
    x=2*np.pi*np.arange(L)/L; X,Y=np.meshgrid(x,x,indexing='ij')
    for nm,th,ph in (('smooth A',1+.6*np.sin(X)*np.cos(Y),.8*np.cos(X)+.5*np.sin(Y)),('smooth B',1.2+.5*np.cos(X),0*X)):
        V=np.stack([np.cos(th/2),np.sin(th/2)*np.exp(1j*ph)],-1)[...,None]; P=V@np.conj(np.swapaxes(V,-1,-2)); I=np.eye(2)
        e=energy_P(P,(I,I)); h=H(P,(I,I)); lam=np.linalg.eigvals(h); d=np.sum(abs(h)**2)-np.sum(abs(lam)**2); print(nm,L,'E- %.4f departure %.4f ratio %.4f'%(e,d,d/e),flush=True)
