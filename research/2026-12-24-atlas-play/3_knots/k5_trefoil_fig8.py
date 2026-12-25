# SCRIPT: K5_TREFOIL_FIG8
# Random gluing of trefoil steps (T=1) and figure-eight steps (T=3, probability p).
# turn = flips per step, exact by integer reduction; hand = Psi per step = mean(T)-3+6*flips.
import random, math
def flips(p,n,seed,a=1,b=3):
    # exact: random word in M(1)=U, M(3)=USUSU in PSL2(Z)=<S,U|S^2,U^3>, reduced as a stack; Psi=#U-#U^-1 of the reduced word
    R=random.Random(seed); st=[]; hand=0
    toks={T:([1]+['S',1]*(T-1)) if T>=1 else None for T in (a,b)}   # M(T)=R^T S=(US)^(T) S = U(SU)^(T-1)
    for _ in range(n):
        for t in toks[b if R.random()<p else a]:
            if t=='S':
                if st and st[-1]=='S': st.pop()
                else: st.append('S')
            else:
                if st and st[-1]!='S':
                    o=st.pop(); s=(o+1)%3; hand-= 1 if o==1 else -1
                    if s: st.append(s); hand+= 1 if s==1 else -1
                else: st.append(1); hand+=1
    return hand/n, len(st)/n
n=4_000_000
for p in (.25,1/3,.4,.5,.6,.75,.9):
    h=[flips(p,n//4,s) for s in range(4)]; H=sum(x[0] for x in h)/4; e=max(abs(x[0]-H) for x in h)
    mT=1+2*p; print('p(fig8)=%.3f mean T=%.3f hand/step %+.5f (spread %.5f) flips/step %.6f  reduced letters/step %.4f'%(p,mT,H,e,(H-(mT-3))/6,sum(x[1] for x in h)/4),flush=True)
print('other two-step mixtures at p=1/2')
for a,b in ((1,2),(1,4),(1,5),(2,3),(2,4),(3,4)):
    h=[flips(.5,300000,s,a,b)[0] for s in range(4)];H=sum(h)/4; print(a,b,'hand/step %+.4f spread %.4f flips %.5f'%(H,max(abs(x-H) for x in h),(H-((a+b)/2-3))/6))
