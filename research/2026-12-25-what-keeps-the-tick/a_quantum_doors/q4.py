# SCRIPT: q4.py   ticks of rotor rooms, narrow side held, long side and time long. Kinematic number 2 arcsinh(sin(pi/2W)).
import subprocess,sys,numpy as np
from q3_rotors import tick
HERE='../a_quantum_doors/'
def build():
    for n in(2,3,4):subprocess.run(['gcc','-O3','-march=native','-ffast-math','-DNC=%d'%n,'-o','/tmp/rotn%d'%n,HERE+'rotn.c','-lm'],check=True)
kin=lambda W,m=0:2*np.arcsinh(np.sqrt(np.sin(np.pi/2/W)**2+m*m/4))
def show(nc,A,B,L,T,be,a,b,l,sw=2500,seed=1):
    o=subprocess.run(['/tmp/rotn%d'%nc,*map(str,(A,B,L,T,be,a,b,l,sw,seed))],capture_output=True,text=True).stdout;s=[]
    for ln in o.splitlines():
        p=ln.split('|');c=np.array([[float(x) for x in q.split()] for q in p[1:]]);m,e,t1,t2=tick(c,T)
        if e<max(.25*m,.02):s.append('%s %.4f(%.0f)'%(p[0].strip(),m,1e4*e))
    print('n%d W%dx%d L%d T%d b%.2f %s,%s long %s | kin %.4f |'%(nc,A,B,L,T,be,a,b,l,kin(A)),' '.join(s),flush=True)
if __name__=='__main__':
    w=sys.argv[1];P,Z,X='+++','--+','+--'
    if w=='build':build();show(3,1,1,1,24,1.2,P,P,P,sw=40000);print('exact',-np.log(1/np.tanh(1.2)-1/1.2))
    if w=='sheet3':   # one short door
        for be in(.8,1.6):
            for W in(2,3,4,6,8):
                for d in(P,Z):show(3,W,1,24,48,be,d,P,P)
    if w=='sheet2':   # two directions: half turn, reflection, plain
        for be in(.6,1.2):
            for W in(2,4,8):
                for d in('++','--','+-'):show(2,W,1,24,48,be,d,'++','++')
    if w=='tube3':
        for be in(.5,.8,1.6):
            for W in(2,3,4):show(3,W,W,16,32,be,Z,X,P,sw=1500)
        for L in(8,32):show(3,3,3,L,32,.8,Z,X,P,sw=1500)
    if w=='tube4':    # SU(2) rooms, doors by conjugation
        for be in(.8,1.6,3.2):
            for W in(2,3,4):show(4,W,W,16,32,be,Z+'+',X+'+','++++',sw=1500)
        show(4,2,2,16,32,1.6,'++++','++++','++++',sw=1500)
    if w=='weak3':    # quiet side of the bulk: when does the bulk own tick take over
        for W in(2,3,4,6,8,12):
            for d in(P,Z):show(3,W,1,24,32,.6,d,P,P,sw=2000)
