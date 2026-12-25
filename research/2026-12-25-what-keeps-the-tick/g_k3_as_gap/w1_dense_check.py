# SCRIPT: W1-DENSE-CHECK. The one-vector solver missed zero swings for q=3, c=3. Redo with a full solve.
import sys; sys.path.insert(0,'.'); from w1_tight_webs import *; from scipy.linalg import eigh
for q,c in ((2,3),(2,4),(3,2),(3,3)):
    d0,d1=web(q,c); rg=d0.shape[1]-1
    # third-kind swings: spectrum of d1^T d1 has rank(d0) zeros from gauge; the rest are real ones
    w=eigh((d1.T@d1).toarray().astype(np.float32),eigvals_only=True); w=w[w>1e-4]; free=d0.shape[0]-rg-len(w)
    print('q=%d c=%d doors %d  free flat directions (circle) %d  lowest nonzero floor %.5f  promise %.3f'%(q,c,d0.shape[0],free,w.min(),q-2*q**.5),flush=True)
