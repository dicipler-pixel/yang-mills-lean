# SCRIPT: d1_meshes.py
# Disagreeing doors (half turns about z and x) on square, triangle, hexagon meshes. Many wild starts.
exec(open('../r2_doors/d0_engine.py').read())
print('prediction 2pi*c: square',2*np.pi,' tri',2*np.pi*3**.5,' hex',2*np.pi/3**.5)
c={'square':1,'tri':3**.5,'hex':3**-.5}
for kind in ('square','tri','hex'):
    for L in (2,3,4,5,6,8,12,16):
        g=sheet(kind,L,L);o=floor(g,6 if L<=8 else 3,L)
        E,n,gr=o[0]
        p=1-0.5*np.sum((n[g[1]]-np.einsum('eij,ej->ei',g[3],n[g[2]]))**2,1)/2   # overlap squared on each door
        price=-np.sum(np.log(p))   # each door sits on two faces, each face pays -1/2 log p
        print(kind,L,'floor %.6f'%E,'all starts',np.round([q[0] for q in o],4),'L^2(lim-E) %.4f'%(L*L*(2*np.pi*c[kind]-E)),'price total/pi %.5f'%(price/np.pi),'g %.0e'%gr,flush=True)
print('square bound L^2(1-cos pi/L):',[round(L*L*(1-np.cos(np.pi/L)),4) for L in (2,4,8,16)])
