# SCRIPT: s4_wall
# trembling wall for the constant swing C=(C1,C2..)/L on flat meshes: W = sum over k of the frequencies of the doors that feel it (they see k+C/L; the two charged parts give 2 x 1/2)
import numpy as np
def square(L,C,d=2):
    k=2*np.pi*np.arange(L)/L; g=[4*np.sin((k+c/L)/2)**2 for c in C]
    s=sum(np.meshgrid(*g,indexing='ij')); return np.sqrt(np.maximum(s,0))*(d-1)
def tri(L,C):  # twisted triangle readings: [[3,f],[f*,3]]; squared frequencies 3 +- |f|
    k=2*np.pi*np.arange(L)/L; a,b=np.meshgrid(k+C[0]/L,k+C[1]/L,indexing='ij'); f=abs(1+np.exp(1j*a)+np.exp(1j*b))
    w=np.sqrt(np.maximum(3-f,0)); w[0,0]=w[0,0] if w[0,0]>1e-6 else 0; hi=np.sqrt(3+f); w=w+hi; w[0,1]+=hi[0,0]; w[0,0]-=hi[0,0]; return w  # gapped k=0 piece is booked with the others
print('L x wall height, C along one side. all = every swing; others = without the k=0 pair (the constant swings themselves)')
for name,F,d,Ls in (('square 2D',lambda L,C:square(L,C),2,(4,8,16,32,64,256)),('triangle 2D',tri,2,(4,8,16,32,64,256)),('cube 3D',lambda L,C:square(L,C,3),3,(4,8,16,32,64))):
    for L in Ls:
        z=[0]*d; w0=F(L,z); row=[]
        for c in (0.25,0.5,1,2,np.pi,2*np.pi):
            w=F(L,[c]+[0]*(d-1)); D=w-w0; a=D.sum(); k0=D.reshape(-1)[0]; row.append(f'{L*a:.4f}/{L*(a-k0):+.4f}')
        print(name,L,'C=.25 .5 1 2 pi 2pi: all/others',' '.join(row))
print('curvature of the OTHERS at C=0 (coefficient kap of |C|^2 in L x wall, mean over directions; negative = pushes away from zero)')
for name,F,d,Ls in (('square 2D',lambda L,C:square(L,C),2,(8,32,128,512)),('triangle 2D',tri,2,(8,32,128,512)),('cube 3D',lambda L,C:square(L,C,3),3,(8,16,32,64))):
    for L in Ls:
        h=.02;z=[0]*d;w0=F(L,z).sum();v=[]
        for i in range(d):
            c=[0]*d;c[i]=h;x=F(L,c);y=F(L,[-u for u in c]);v.append(L*((x.sum()-x.reshape(-1)[0]+y.sum()-y.reshape(-1)[0])/2-w0)/h**2)
        print(name,L,np.round(v,5))
print('circle turns: the frequencies do not contain C at all, so the wall is 0 at every C and L (exact for the quadratic trembling)')
