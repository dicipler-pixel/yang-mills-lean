# SCRIPT: NODE-IS-A-FACE-01
# Swings of light hung on a tree: every branch has length 1 (every branch costs the same), light runs at speed 1.
# One line in, q lines out. Light on the tree: u'' = -k^2 u on each edge, u continuous, slopes balance at a node.
# Admittance of an edge looking outward, Y = I/V. Leaf load Y_L. Going in through one node and one edge: Y -> (qY + i t)/(1 + i q Y t), t = tan k.
import numpy as np
q=5; G=(q-1)/(q+1); kw=np.arcsin(G)
print('q',q,'Gamma',G,'wall k = arcsin Gamma',kw,'deg',np.degrees(kw),' sqrt(1-Gamma^2)',np.sqrt(1-G*G),' 2sqrt q/(q+1)',2*np.sqrt(q)/(q+1))
# A. face scattering of a node, from the wave equation directly (no Gamma put in): unknown r and transmitted a on each of q lines
A=np.array([[1,-1],[1,q]],float)   # 1+r=a ; 1-r=q a   -> [-r.. solve
r,a=np.linalg.solve(np.array([[1,-1],[1,q]],float),np.array([-1,1],float)); print('A. node: returned amplitude r',r,' returned share',r*r,' passed share q a^2',q*a*a,' sum',r*r+q*a*a,' 1-Gamma^2',1-G*G)
# B. infinite tree input admittance: iterate with a little loss, compare with closed form
def Yin(k,q,loss,n=200000):
    t=np.tan(k+1j*0-1j*loss) ; Y=1.0+0j
    for _ in range(n):
        Y=(q*Y+1j*t)/(1+1j*q*Y*t)
    return Y
# (the very first run used too little loss inside the band and had not settled; this one has)
print('B. k, |Y|*sqrt(q), arg Y (deg), smith point w=(1-Y sqrt q)/(1+Y sqrt q)')
for k in [0.05,0.3,0.6,0.70,kw-0.002,kw+0.002,0.76,0.9,1.2,1.5]:
    Y=Yin(k,q,1e-5,2500000 if abs(k-kw)<.01 else 700000); s=Y*np.sqrt(q); w=(1-s)/(1+s)
    print('  k=%.4f |Y|sqrtq=%.6f arg=%9.4f  Smith=%.5f%+.5fi |Smith|=%.6f'%(k,abs(s),np.degrees(np.angle(Y)),w.real,w.imag,abs(w)))
# C. finite trees: radially symmetric sector, and every antisymmetric sector (modes that start at a node at depth m: clamp there).
# exact mode finder by counting sign changes of a 1D Sturm problem: use transfer from leaf inward; real form w: u'/(k u)
def Fclamp(k,n,q,s):
    # from leaf inward n edges; leaf: u'(leaf outward) = -s u . returns (u at the root end of n-th edge) for clamped root, number of zeros (Sturm count)
    u,v=1.0,s/k   # v = (inward slope)/k ; inward slope = +s u
    nz=0; c,S=np.cos(k),np.sin(k)
    for e in range(n):
        # u(x)=u cos kx + v sin kx on (0,1]; count zeros
        ph=np.arctan2(v,u)       # u = R cos(kx - ph)
        a0=(-ph-np.pi/2)/np.pi; a1=(k-ph-np.pi/2)/np.pi
        nz+=int(np.floor(a1)-np.floor(a0))
        u,v=u*c+v*S,-u*S+v*c
        v=v*q                    # q children feed one parent: slope adds up
        m=max(abs(u),abs(v)); u/=m; v/=m
    return u,nz
def lowest(n,q,s):
    lo,hi=1e-300,np.pi
    lo=1e-40
    for _ in range(200):
        mid=(lo*hi)**.5 if lo<1e-3 else (lo+hi)/2
        if Fclamp(mid,n,q,s)[1]>=1: hi=mid
        else: lo=mid
    return hi
print('C. slowest swing, clamped at the inner node, n generations out. leaves open (s=0), clamped (s=1e9), and leaf spring s')
sc=np.sqrt(q)*kw; print('   predicted leaf-spring threshold s* = sqrt q * arcsin Gamma =',sc)
for n in [1,2,3,5,8,12,20,40,80]:
    print('  n=%3d open %.3e  open*q^(n/2) %.4f | s=0.5 %.6f | s=1.4 %.6f | s=s* %.6f | s=1.9 %.6f | clamped %.6f  (clamped-wall)*n^2 %.4f'%(n,lowest(n,q,0),lowest(n,q,0)*q**(n/2),lowest(n,q,.5),lowest(n,q,1.4),lowest(n,q,sc),lowest(n,q,1.9),lowest(n,q,1e9),(lowest(n,q,1e9)-kw)*n*n))
print('   wall',kw)
# D. leaf mode formula: s = k w-(k), w- small root of w^2 t/q - w(1-1/q) + t = 0
def s_of(k):
    t=np.tan(k); B=1-1/q; return k*(B-np.sqrt(max(0,B*B-4*t*t/q)))/(2*t/q)
from scipy.optimize import brentq
for s in [.5,1.0,1.4]:
    kk=brentq(lambda k:s_of(k)-s,1e-6,kw); print('D. s=%.2f leaf mode from formula %.6f, from tree n=80 %.6f'%(s,kk,lowest(80,q,s)))
