# SCRIPT: W07_PRODUCT_IDENTITY_SYMBOLIC
# X = w^2-v'^2, r^2 = W^2-v'^2 = E0*Epi, u^2 = v^2+w^2-v'^2-W^2, v = v'W/w
import sympy as sp
w,W,p=sp.symbols('w W p',positive=True)   # p = v'
X=w**2-p**2; r2=W**2-p**2; u2=(p*W/w)**2+w**2-p**2-W**2
s2=u2*w**2/X**2; k2=p**2/W**2
print('cn^2 = r^2/X      :',sp.simplify(1-s2-r2/X)==0)
print('dn^2 = w^2r^2/(W^2X):',sp.simplify(1-k2*s2-w**2*r2/(W**2*X))==0)
print('(k1 sn/(cn dn))^2 = u^2/r^2:',sp.simplify(r2/W**2*s2/((1-s2)*(1-k2*s2))-u2/r2)==0)
