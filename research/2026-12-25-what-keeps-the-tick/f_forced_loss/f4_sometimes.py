# SCRIPT: F4_SOMETIMES
# Ledger of M units. Each joining by 2 takes one unit with chance p, nothing otherwise. K = joinings until empty; tick 2^-K.
# A sheet of L by L starting spots holds L^2 such histories; no history can be longer than log2 L joinings.
import numpy as np
from scipy.stats import nbinom,binom
rng=np.random.default_rng(3); M=4
print('p, median tick, mean size 2^K (exact, None = endless), exact slowest-tick exponent of sheet: min(1, 2 ln2/|ln(1-p)|)')
for p in (1.,.9,.8,.6,.4):
    K=M+(rng.negative_binomial(M,p,10**6) if p<1 else np.zeros(10**6)); q=1-p
    mean=(2*p/(1-2*q))**M if 2*q<1 else None
    row=[]
    for k in (6,10,14,18,30,60):   # L=2^k ; expected slowest tick, exact from the law of the largest of L^2
        js=np.arange(M,k); 
        # chance one history still unfinished after j joinings
        surv=binom.cdf(M-1,js,p); notall=-np.expm1(4.**k*np.log1p(-np.minimum(surv,1-1e-16)))
        EK=M+notall.sum(); row.append(round(EK,2))
    ex=min(1,2*np.log(2)/-np.log(q)) if q>0 else 0
    print(p,2.**-np.median(K),mean,'sampled mean %.4g'%np.mean(2.**K),'slowest K at log2 L=6,10,14,18,30,60',row,'exponent',round(ex,4))

