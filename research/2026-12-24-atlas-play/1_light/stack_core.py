# SCRIPT: STACK-CORE
# One face = Smith step g = tanh(tau/2). One layer = turn phi (one-way phase). Lossless unless eps > 0.
# Face B = [[ch,sh],[sh,ch]] (half rapidity), line R = diag(e^{-i phi}, e^{i phi}). Pass T = 1/|M11|^2, return r = M21/M11.
import numpy as np
def run(gs, phi, eps=0.0):
    # returns ln(1/T) and r for a stack of faces gs with one common layer phase phi (array); scaled, so no overflow
    phi=np.asarray(phi,float); L=np.zeros(phi.shape)
    a=np.ones(phi.shape,complex); b=np.zeros(phi.shape,complex)   # wave leaving at the far side: forward 1, backward 0
    p=np.exp(-1j*phi+eps); q=np.exp(1j*phi-eps)
    for k,g in enumerate(list(gs)[::-1]):
        if k: a=a*p; b=b*q
        c=1/np.sqrt(1-g*g); a,b=c*(a+g*b),c*(g*a+b)
        s=np.abs(a); L+=np.log(s); a=a/s; b=b/s
    return 2*L, b/a
def grid(n): return (np.arange(n)+.5)*np.pi/n            # one full turn of colour (phi mod pi)
