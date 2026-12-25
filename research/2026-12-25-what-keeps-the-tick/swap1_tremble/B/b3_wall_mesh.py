# SCRIPT: b3_wall_mesh.py
# H2: trembling energy of all charged swings on an L^d mesh with a constant commuting swing C (per door, first direction).
# charged swing at wave k has frequency 2 sqrt(sum sin^2((k_j+C_j)/2)); two charges, (d-1) polarisations: prefactor (d-1)*1 (=2 charges * 1/2)
import numpy as np
def V(L,d,C):
    k=2*np.pi*np.arange(L)/L
    s=[4*np.sin((k+(C if j==0 else 0))/2)**2 for j in range(d)]
    t=s[0]
    for j in range(1,d): t=np.add.outer(t,s[j])
    return (d-1)*np.sqrt(np.maximum(t,0)).sum()
print('wall height V(pi/L)-V(0); times L; period check V(2pi/L)-V(0)')
for d,Ls in ((2,(8,16,32,64,128,256,512)),(3,(8,16,32,64,128,192))):
    for L in Ls:
        a=V(L,d,0);b=V(L,d,np.pi/L);c=V(L,d,2*np.pi/L)
        print(d,L,'%.6f %.4f %.1e'%(b-a,(b-a)*L,c-a))
print('split of the wall: share of the constant pair (k=0) and of all the OTHER swings, at small C=0.1/L and at pi/L (times L)')
for d,L in ((2,64),(2,256),(3,32),(3,96)):
    for f in (0.1,0.5,1.5,np.pi):
        C=f/L; tot=(V(L,d,C)-V(L,d,0))*L; z=(d-1)*2*np.sin(C/2)*L
        print(d,L,'C L=%.2f total %.4f  constant pair %.4f  others %.4f'%(f,tot,z,tot-z))
print('tick of the angle t=C L (0..2pi, reflection-even states): H = -(g2 L^(2-d)/2) d^2/dt^2 + V')
def tick(L,d,g2,wall=1):
    M=400; t=2*np.pi*np.arange(M)/M; h=2*np.pi/M
    v=np.array([V(L,d,x/L) for x in t[:M//2+1]]); v=np.concatenate([v,v[1:M//2][::-1]]); v=wall*(v-v.min())
    c=g2*L**(2-d)/2/h**2
    H=np.diag(v+2*c)-c*(np.eye(M,k=1)+np.eye(M,k=-1)); H[0,-1]=H[-1,0]=-c
    P=np.zeros((M,M)); 
    for i in range(M): P[i,(-i)%M]=1
    e,U=np.linalg.eigh(H+50*(np.eye(M)-P)/2*max(1,abs(c)))
    return e[1]-e[0]
for d,Ls in ((3,(8,16,32,64)),(2,(8,16,32,64,128,256))):
    for g2 in (0.1,0.5):
        for L in Ls:
            a=tick(L,d,g2);b=tick(L,d,g2,0); print(d,'g2',g2,'L',L,'tick %.6f x L %.4f | wall removed %.6f'%(a,a*L,b))
print('neutral swing (same colour as C), untouched by C: 2 sin(pi/L):',[round(2*np.sin(np.pi/L),5) for L in (8,16,32,64,128)])
