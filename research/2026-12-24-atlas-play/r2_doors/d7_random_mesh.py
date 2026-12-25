# SCRIPT: d7_random_mesh.py
import os
for q in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[q]="1"
# Doors on random triangle meshes and on their duals. Mesh part = sqrt(det M), M the pull of the bare graph (linear solve, no field).
# Expected: floor -> 2pi sqrt(det M), and primal times dual = 1.
exec(open('../r2_doors/d0_engine.py').read())
from scipy.spatial import Delaunay
from scipy.sparse.linalg import spsolve
def mesh(N,seed,stretch=1.):
    rng=np.random.default_rng(seed);p=rng.random((N,2));sh=np.array([(a,b) for a in(-1,0,1) for b in(-1,0,1)])
    P=np.concatenate([p+s for s in sh]);idx=np.tile(np.arange(N),9);wr=np.repeat(sh,N,0)
    T=Delaunay(P*[stretch,1]);cen=P[T.simplices].mean(1);inside=np.all((cen>=0)&(cen<1),1)
    key={};ed={};faces=[]
    for q in range(len(T.simplices)):
        c=np.floor(cen[q]).astype(int);t=T.simplices[q]
        k=frozenset((idx[a],)+tuple(wr[a]-c) for a in t)
        key[q]=k
        if inside[q]: faces.append(q)
    fid={key[q]:i for i,q in enumerate(faces)}
    I=[];J=[];W=[];dI=[];dJ=[];dW=[]
    for q in faces:
        t=T.simplices[q]
        for o in range(3):
            a,b=t[(o+1)%3],t[(o+2)%3];nb=T.neighbors[q][o];c=np.floor(cen[nb]).astype(int)
            i=fid[key[q]];j=fid[key[nb]]
            if (idx[a],*wr[a])>(idx[b],*wr[b]): a,b=b,a
            e=(idx[a],idx[b],*(wr[b]-wr[a]));er=(idx[b],idx[a],*(wr[a]-wr[b]))
            if e in ed or er in ed: continue
            ed[e]=1;I.append(idx[a]);J.append(idx[b]);W.append(wr[b]-wr[a]);dI.append(i);dJ.append(j);dW.append(c)
    return (N,np.array(I),np.array(J),np.array(W)),(len(faces),np.array(dI),np.array(dJ),np.array(dW))
def pull(m):
    N,I,J,W=m;E=len(I);D=sp.csr_matrix((np.r_[-np.ones(E),np.ones(E)],(np.r_[:E,:E],np.r_[I,J])),shape=(E,N))
    L=(D.T@D).tocsc();b=-D.T@W.astype(float);x=np.zeros((N,2));S=L[1:,1:]
    for a in(0,1): x[1:,a]=spsolve(S,b[1:,a])
    r=D@x+W;return r.T@r
def doors(m,A=RZ,B=RX):
    N,I,J,W=m;return N,I,J,np.array([np.linalg.matrix_power(A if a>=0 else A.T,abs(a))@np.linalg.matrix_power(B if b>=0 else B.T,abs(b)) for a,b in W])
for N,seed,st in((100,1,1),(400,2,1),(400,4,3),(1600,3,1)):
    pr,du=mesh(N,seed,st);out=[]
    for nm,m in(('triangles',pr),('dual',du)):
        c=np.sqrt(np.linalg.det(pull(m)));rg=np.random.default_rng(1);G=doors(m);oo=[relax(G,rg.normal(size=(m[0],3)),it=1200) for _ in range(3)];oo.sort(key=lambda q:q[0]);E=oo[0][0];out.append((nm,m[0],len(m[1]),'mesh part %.5f'%c,'floor/2pi %.5f'%(E/2/np.pi),'ratio %.5f'%(E/2/np.pi/c),'slope left %.0e'%oo[0][2]));out.append(c)
    print('points',N,'stretch',st,out[0],out[2],'product of mesh parts %.10f'%(out[1]*out[3]),flush=True)
