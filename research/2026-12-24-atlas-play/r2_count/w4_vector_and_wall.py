# SCRIPT: R2C_W4_VECTOR_AND_WALL  A explicit eigenvector test; B product; C quarter step and loops, own integrals; D raw levels past the wall
exec(open('w3_derivation.py').read().split("for (v,M) in [")[0])
import random
print('A: r analytic inside, n r - Gamma r analytic outside. size of the forbidden Fourier part over the allowed part')
for (v,M) in [(mpf('.5'),mpc('.4','.27')),(mpf('.35'),mpc('.25','.3'))]:
    w=mpf(1);z1,z2=setup(v,w,M);Ef=lambda z:E2(v,w,M,z)
    a1,a3,E0,circ,_,f1,f3,_,_=ladder_by_integrals(v,w,M); D,om,_,_=formula(v,w,M)
    for h in range(-2,3):
        lam=(2j*pi*h-a3/2)/a1
        for extra in (0,1j*pi):
            l=lam+extra/a1; n=512
            # W(1) from z1 with z=z1+(1-z1)s^2
            q=1-z1; nd=200; W=mpf(0); Ee=E0
            for i in range(nd-1,-1,-1):
                A=mpf(i)/nd;B=mpf(i+1)/nd
                for x,wt in reversed(GL):
                    s=(A+B)/2+(B-A)/2*x; z=z1+q*s*s; e=sqrt(Ef(z)); e=-e if (e*conj(Ee)).real<0 else e; Ee=e
                    W+=wt*(B-A)/2*2*q*s*(l/(z*e)-M*w/(2*(v+w*z)*e))
            # round the circle
            zs=[expjpi(mpf(2)*i/n) for i in range(n)]; r=[];nr=[]; e=E0; pf=1/sqrt(v+w); Wc=W; g5=GL
            for i in range(n):
                z=zs[i]; e2=sqrt(Ef(z)); e=-e2 if (e2*conj(e)).real<0 else e2
                p2=1/sqrt(z*(v+w*z)); pf=-p2 if (p2*conj(pf)).real<0 else p2
                up=pf/e*exp(Wc); dn=-pf/e*exp(-Wc)
                P=(up*(v+w*z),up*(e-M)); Q=(dn*(v+w*z),dn*(-e-M))
                r.append((P[0]+Q[0],P[1]+Q[1])); nr.append((P[0]-Q[0],P[1]-Q[1]))
                za=z; zb=zs[(i+1)%n]; ee=e
                for x,wt in GL[::1]:
                    y=(za+zb)/2+(zb-za)/2*x; t=sqrt(Ef(y)); t=-t if (t*conj(ee)).real<0 else t; ee=t
                    Wc+=wt*(zb-za)/2*(l/(y*t)-M*w/(2*(v+w*y)*t))
            F=lambda f,m,c:fsum(f[i][c]*expjpi(-mpf(2)*((i*m)%n)/n) for i in range(n))/n
            neg=sum(abs(F(r,m,c)) for m in range(-6,0) for c in (0,1)); pos=sum(abs(F(r,m,c)) for m in range(0,6) for c in (0,1))
            if neg/pos>1e-3: continue
            G=F(nr,0,0)/F(r,0,0); bad=sum(abs(F(nr,m,c)-G*F(r,m,c)) for m in range(0,6) for c in (0,1))/pos
            ep=2*atanh(G); miss=min(abs(mpc((ep-j*D-om).real,((ep-j*D-om).imag+pi)%(2*pi)-pi)) for j in range(-6,7))
            print('  v=%s M=%s eps=%s negative part %s  C r-nu r %s  miss from ladder %s'%(nstr(v,3),nstr(M,3),nstr(ep,8),nstr(neg/pos,3),nstr(bad,3),nstr(miss,3)),flush=True)
print('B: product over both ends against M/r, and det(1-2C) of a raw odd block')
random.seed(3); wst=0
for _ in range(30):
    v=mpf(random.uniform(.1,.9));M=mpc(random.uniform(.02,1.2),random.uniform(-.4,.6)*1);D,om,E0,Ep=formula(v,mpf(1),M)
    if D.real<0: D=-D
    p=tanh(om/2)
    for j in range(1,40): p*=tanh((j*D+om)/2)*tanh((-j*D+om)/2)
    for j in range(40): p*=tanh(((j+.5)*D-om)/2)*tanh((-(j+.5)*D-om)/2)
    r=sqrt(E0*Ep); wst=max(wst,min(abs(p*r/M-1),abs(p*r/M+1)))
print('  30 points, worst relative miss up to sign',nstr(wst,3))
v,M=mpf('.4'),mpc('.3','.25'); C=block(v,mpf(1),M,9,odd=True); _,_,E0,Ep=formula(v,mpf(1),M)
print('  raw 17-site block det(1-2C)=',nstr(det(eye(17)-2*C),12),' M/r=',nstr(M/sqrt(E0*Ep),12))
print('C: just past the wall, v=.5 w=1')
for g in ('.6','.8','1.1','1.4'):
    D,om,_,_=formula(mpf('.5'),mpf(1),mpc(mpf(10)**-20,mpf(g))); K=2*pi/D
    print('  gamma=%s 2pi/Delta=%s omega/Delta=%s'%(g,nstr(K,10),nstr(om/D,10)))
