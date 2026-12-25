# SCRIPT: t1_sheet.py
# One loop, bow tie, sheet, solid: how the least misfit changes with size. Both books.
import sys; sys.path.insert(0,'../8_flow')
from doors import *
C,S=clock_shift(2); I=np.eye(2,dtype=complex)
def best(shape,doors,sign=-1,n=4,k=1,r=2):
    out=[solve(shape,r,k,doors,seed=s,sign=sign) for s in range(n)]
    return min(out,key=lambda t:t[0]),sorted(round(o[0],5) for o in out)
print('SHEET L x L, doors sz, sx. floor(lin)=L^2(1-cos pi/L)')
for L in (1,2,3,4,6,8,12,16,24):
    (e,P),al=best((L,L),(C,S)); q=face_flux(P,(C,S)).sum()/(2*np.pi) if L>1 else 0
    print(L,'E-min %.6f'%e,'lin %.6f'%(L*L*(1-np.cos(np.pi/L))),'flux/2pi %.6f'%q,'L^2(2pi-E) %.4f'%(L*L*(2*np.pi-e)),'E-/budget %.5f'%(e/(8*L*L)),al)
print('controls: one twisted door only / none'); 
for L in (4,8,12): print(L,best((L,L),(C,I))[1],best((L,L),(I,I))[1])
print('SHAPES a x b')
for a,b in ((4,8),(4,16),(4,32),(8,16),(8,32),(8,64),(12,24)):
    (e,P),al=best((a,b),(C,S),n=3); print(a,b,'E- %.6f'%e,'lin %.4f'%(a*b*min(1-np.cos(np.pi/a),1-np.cos(np.pi/b))),al)
print('OPPOSITE BOOK, E+ min by parity (floor is reached by mirrors: E+ = 2 per edge)')
for a,b in ((4,4),(8,8),(12,12),(3,3),(5,5),(9,9),(4,5),(8,9),(5,8)):
    x=best((a,b),(C,S),sign=1,n=4)[0][0]-4*a*b; y=best((a,b),(I,I),sign=1,n=4)[0][0]-4*a*b
    print(a,b,'E+ excess turning doors %.6f'%x,' plain doors %.6f'%y)
print('SOLID L^3 with two turning doors; and all three (sz,sx,sy)')
Y=1j*S@C
for L in (2,3,4,6,8): 
    print(L,'two %.5f'%best((L,L,L),(C,S,I),n=2)[0][0],'three %.5f'%best((L,L,L),(C,S,Y),n=2)[0][0])
