# SCRIPT: k3_circle_solid
# (d) circle doors in the solid at gentle coupling: does the "nothing leans together" test pass while the tick dies?
import numpy as np, ctypes
C=ctypes.CDLL('./k3.so');D=ctypes.POINTER(ctypes.c_double);C.run.argtypes=[ctypes.c_int]*2+[ctypes.c_double]+[ctypes.c_int]*4+[D]*3
print('L | tick of longest wave at t=1,2,3 | 2 asinh(sin(pi/L)) free wave | lean test: spread of the plain-loop reading per place')
for L,T,per in ((4,16,250),(6,16,75),(8,16,32),(10,16,17),(12,20,8)):
    nb=20;w=np.zeros((nb,T));e=np.zeros((nb,T));v=np.zeros(nb);C.run(L,T,2.0,200,nb,per,1,*[x.ctypes.data_as(D) for x in (w,e,v)])
    def ana(i):
        m=w[i].mean(0);return np.array([np.arccosh(max(1,(m[t-1]+m[t+1])/2/m[t])) for t in (1,2,3)]+[(e[i,0].mean()-v[i].mean()**2)/L**3])
    f=ana(np.arange(nb));J=np.array([ana(np.delete(np.arange(nb),i)) for i in range(nb)]);er=np.sqrt((nb-1)*J.var(0))
    print(L,' '.join(f'{a:.3f}({b:.3f})' for a,b in zip(f[:3],er)),f'| {2*np.arcsinh(np.sin(np.pi/L)):.3f} | {f[3]:.4f}({er[3]:.4f})',flush=True)
print('\njoin through doors that turn with the common swing itself, against the plain join. Wall of the charged partners for one common swing C per block, whole sheet of n x n blocks')
print('n | plain join, C=.5, pi | turning join, C=.5, pi, highest over C')
for n in (4,8,16,32,64):
    k=2*np.pi*np.arange(n)/n; W=lambda a,b:np.sqrt(4*np.sin((k[:,None]+a)/2)**2+4*np.sin(k[None]/2)**2+b*b).sum(); z=W(0,0)
    print(n,f'{W(0,.5)-z:.3f} {W(0,np.pi)-z:.2f} | {W(.5,0)-z:.4f} {W(np.pi,0)-z:.4f} {max(W(c,0)-z for c in np.linspace(0,2*np.pi/n,41)):.4f}')
