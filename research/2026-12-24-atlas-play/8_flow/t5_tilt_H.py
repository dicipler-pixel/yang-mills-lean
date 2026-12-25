# SCRIPT: t5_tilt_H.py
# H = D + A on the sheet of rooms
import numpy as np
def H(P,doors):
    a,b=P.shape[:2]; h=np.zeros((a*b*2,a*b*2),complex); id=lambda i,j:2*((i%a)*b+j%b)
    for i in range(a):
        for j in range(b):
            u=id(i,j); h[u:u+2,u:u+2]=P[i,j]
            for ax,U in enumerate(doors):
                v=id(i+(ax==0),j+(ax==1)); W=U if (i==a-1 if ax==0 else j==b-1) else np.eye(2)
                h[u:u+2,v:v+2]+=W; h[v:v+2,u:u+2]-=W.conj().T
    return h
