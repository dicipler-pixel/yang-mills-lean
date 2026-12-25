# SCRIPT: V1-VACUA-PY
# How many ways can every triangle close with p-fold turns on the doors, without being the plain vacuum? (free p-turns = dim of first cohomology mod p)
import sys,subprocess,numpy as np; sys.path.insert(0,'.'); from w1_tight_webs import web
from scipy.sparse.csgraph import breadth_first_order; import scipy.sparse as sp
for q,c,p in ((3,2,3),(3,2,2),(3,3,2),(3,3,3),(5,2,2),(5,2,5)):
    d0,d1=web(q,c); ne,nv=d0.shape; co=d0.tocsr(); a=np.zeros(ne,int); b=np.zeros(ne,int)
    x=co.tocoo(); a[x.row[x.data<0]]=x.col[x.data<0]; b[x.row[x.data>0]]=x.col[x.data>0]
    M=sp.csr_matrix((np.arange(1,ne+1),(a,b)),shape=(nv,nv)); M=(M+M.T).tocsr(); o,pr=breadth_first_order(M,0,directed=False)
    tree={M[i,pr[i]]-1 for i in o[1:]}; keep=np.array([e for e in range(ne) if e not in tree]); ix=-np.ones(ne,int); ix[keep]=np.arange(len(keep))
    t=d1.tocoo(); s='%d %d %d\n'%(p,d1.shape[0],len(keep))+'\n'.join('%d %d %d'%(i,ix[j],v) for i,j,v in zip(t.row,t.col,t.data) if ix[j]>=0)
    print('q=%d c=%d turns of order %d:'%(q,c,p),subprocess.run(['./v1'],input=s,capture_output=True,text=True).stdout.strip(),flush=True)
