# SCRIPT: q7_lines.py   lines instead of arrows: one narrow door turned by 0, 90, 120, 180 degrees about z
import subprocess,sys,numpy as np
from q3_rotors import tick
def show(W,L,T,c,th,sw=2500,seed=1,st=1):
    o=subprocess.run(['/tmp/lines',*map(str,(W,L,T,c,th,sw,seed,st))],capture_output=True,text=True).stdout.splitlines();s=[]
    for ln in o[:3]:
        p=ln.split('|');C=np.array([[float(x) for x in q.split()] for q in p[1:]]);m,e,_,_=tick(C,T);s.append('%s %.4f(%.0f)'%(p[0].strip(),m,1e4*e))
    print('lines W%d L%d T%d c%.1f turn %d start %s | kin %.4f |'%(W,L,T,c,th,'z' if st else 'wild',2*np.arcsinh(np.sin(np.radians(th)/2/W))),' '.join(s),'nz2',o[3][1:],flush=True)
if __name__=='__main__':
    for c in(2.5,4.):
        for W in(2,3,4,6):
            for th in(120,): show(W,24,40,c,th); 
    for L in(8,16,48): show(3,L,40,2.5,120)
    show(3,24,40,2.5,120,st=0)
    for th in(0,60,90,150,180):show(3,24,40,2.5,th)
    for c in (1.,1.5,2.): show(3,24,40,c,120)
