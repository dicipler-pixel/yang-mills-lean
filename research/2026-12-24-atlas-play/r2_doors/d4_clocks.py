# SCRIPT: d4_clocks.py
# Every room gets a clock: n'' = -grad E on its sphere (unit weight). Also the spinning-top rule n' = n x grad E.
exec(open('../r2_doors/d0_engine.py').read())
def dense(g,n):return np.linalg.eigvalsh(hessian(g,n).toarray())
def top(g,n):
    H=hessian(g,n).toarray();N=g[0];Jm=np.kron(np.eye(N),np.array([[0,1.],[-1,0]]))
    return np.sort(np.abs(np.linalg.eigvals(Jm@H).imag))[::2]
Rz=lambda a:np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
cases={'plain,plain':(I3,I3),'plain,half z':(I3,RZ),'half z,half z':(RZ,RZ),'half z,half x (disagree)':(RZ,RX)}
for nm,(A,B) in cases.items():
    for L in (4,6,8,12,16,24,32):
        g=sheet('square',L,L,A,B)
        if nm.endswith('(disagree)'): E,n,gr=floor(g,3,1)[0] if L<=16 else relax(g,np.kron(1,np.repeat(np.repeat(prev.reshape(Lp,Lp,3),L//Lp if L%Lp==0 else 2,0),L//Lp if L%Lp==0 else 2,1)[:L,:L].reshape(-1,3)))
        else: n=np.tile([0,0,1.],(L*L,1));E=.5*n.ravel()@(K_of(g)@n.ravel())
        if L in(12,16):prev=n;Lp=L
        t=dense(g,n)[:6] if L<=16 else ticks(g,n,6)
        s='' if L>12 else ' top rule L^2 w: '+str(np.round(L*L*top(g,n)[:4],4))
        print(nm,L,'E %.5f'%E,'L*tick',np.round(L*np.sqrt(np.maximum(t,0)),4),s,flush=True)
print('fate of the two sliding ticks, disagreeing doors (raw squared tick):')
for kind in('square','tri','hex'):
    for L in range(3,11):
        g=sheet(kind,L,L);E,n,gr=floor(g,4,2)[0];t=dense(g,n)
        print(kind,L,'squared ticks',['%.3e'%q for q in t[:4]],'L*third %.4f'%(L*t[2]**.5),'grad %.0e'%gr,flush=True)
