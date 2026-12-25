# SCRIPT: 11_ENDS_AND_LOSS
# (a) the turn chi of a word at the wall: words whose two ends differ against words whose two ends agree (50 digits).
# (b) nested twins with loss in every seam: through-current and echo size.
# (c) twins at a thick wall: how much does one more step split their offsets?
from mpmath import mp, mpf, mpc, matrix, cosh, sinh, exp, arg, pi, asinh, acosh, log, fabs
mp.dps=60
def word(w,t,k,loss=0):
    M=matrix([[1,0],[0,1]])
    for j,x in enumerate(w):
        c,s=cosh(mpf(t)/2),x*sinh(mpf(t)/2)
        if j: p=(k+1j*mpf(loss))/2; M=M*matrix([[exp(1j*p),0],[0,exp(-1j*p)]])
        M=M*matrix([[c,s],[s,c]])
    return M
def comp(u,v): return [a*b for a in u for b in v]
off=lambda M: 2*asinh(fabs(M[0,1])); dphi=lambda a,b: float(fabs(arg(b/a)))/float(pi)
t,k=mpf(7)/10,mpf('0.4')   # inside the gap of the plain chain
for name,v in (('ends differ',[-1,-1,1]),('ends agree',[-1,-1,1,-1])):
    print(name)
    for m in (1,5,20,60,120):
        # long word: thick plain cap of v[0], then v, then thick plain cap of v[-1]
        w=[v[0]]*m+v+[v[-1]]*m; A,Bb=word(w,t,k),word(w[::-1],t,k)
        ea,eb=A[0,1]/A[1,1],Bb[0,1]/Bb[1,1]; A2,B2=word(w+[1],t,k),word(w[::-1]+[1],t,k)
        print('  cap %3d offset %8.3f  gap of offsets %s  echo turned by %.12f half turns  split after one more step %.6f'%(m,float(off(A)),mp.nstr(fabs(off(A)-off(Bb)),2),dphi(ea,eb),float(fabs(off(A2)-off(B2)))))
print('(b) loss')
for loss in (0,'0.05','0.3'):
    w1,w2=comp([-1,-1,1],[-1,-1,1]),comp([-1,1,1],[-1,-1,1])
    A,Bb=word(w1,t,1,mpf(loss)),word(w2,t,1,mpf(loss))
    w3=comp([1,-1,1,1],[1,-1,-1]); C=word(w3,t,1,mpf(loss)); E=word(comp([1,-1,1,1],[-1,-1,1]),t,1,mpf(loss))
    pr=lambda M: (float(1/fabs(M[1,1])**2),float(fabs(M[0,1]/M[1,1])))
    print('  loss',loss,' outer reversed: through %.12f / %.12f, echo size %.6f / %.6f'%(pr(A)[0],pr(Bb)[0],pr(A)[1],pr(Bb)[1]),' inner reversed: through %.12f / %.12f, echo size %.6f / %.6f'%(pr(C)[0],pr(E)[0],pr(C)[1],pr(E)[1]))
