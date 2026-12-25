# SCRIPT: TOY1-ENDLESS
import sys; sys.path.insert(0,'../1_light')
import numpy as np
from stack_core import run,grid
from scipy.integrate import quad
print('A. N like faces; colour average of T, of ln(1/T)/N, against 1-g and -ln(1-g^2)')
for g in (.2,.5,1/np.sqrt(2),.9):
    for N in (1,2,3,10,30,100,300):
        ph=grid(400003 if N>=100 else 200003); L,r=run([g]*N,ph)
        print('g=%.4f N=%4d <T>=%.6f  1-g=%.6f  1-g^2=%.6f ray=%.6f | ledger/face %.6f exact %.6f'%(g,N,np.exp(-L).mean(),1-g,1-g*g,(1-g*g)/(1+(N-1)*g*g),L.mean()/N,-np.log(1-g*g)))
print('B. half-endless stack: 1-|r|^2 averaged, pass share, and where the ledger is paid')
for g in (.2,.5,1/np.sqrt(2),.9):
    ph=grid(2000001); tr=np.cos(ph)/np.sqrt(1-g*g); gap=abs(tr)>1
    # fixed point of r -> (g+w)/(1+g w), w=r e^{2i phi}, |r|<=1
    e=np.exp(2j*ph); A=g*e; Bq=1-e; d=np.sqrt(Bq*Bq+4*A*g+0j)
    r1=(-Bq+d)/(2*A); r2=(-Bq-d)/(2*A); r=np.where(abs(r1)<abs(r2),r1,r2)
    gam=np.where(gap,2*np.arccosh(np.maximum(1,abs(tr))),0)
    m=1-abs(r)**2; rin=r[gap]; 
    th=np.angle(rin*np.exp(1j*ph[gap])); order=np.argsort(np.where(ph[gap]>np.pi/2,ph[gap]-np.pi,ph[gap]))
    u=np.unwrap(np.angle(rin)[order])
    print('g=%.4f half-endless pass %.6f  share %.6f exact 1-(2/pi)asin g=%.6f  ledger in gap %.6f of %.6f  turn of r across gap/pi %.5f'%(g,m.mean(),1-gap.mean(),1-2/np.pi*np.arcsin(g),gam.mean(),-np.log(1-g*g),(u[-1]-u[0])/np.pi))
print('C. the wall colour sin(phi)=g : T dies like a power, not an exponential')
g=.5
for N in (10,100,1000,10000):
    L,r=run([g]*N,np.array([np.arcsin(g),0.,np.pi/2])); print(N,'T=%.4e'%np.exp(-L[0]),'1/(1+N^2 g^2/(1-g^2))=%.4e'%(1/(1+N*N*g*g/(1-g*g))),'mid gap ln1/T per face %.5f tau=%.5f'%(L[1]/N,2*np.arctanh(g)),'top of band T=%.4f'%np.exp(-L[2]))
