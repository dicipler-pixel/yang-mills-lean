# SCRIPT: K3_RUN
# Runs K3_ANGLE. Prediction (derived before the run): angle = [pi*a/2 -+ arctan(beta*tan(pi*a/2))]/(1+a), a = stable index;
# up-kicks (beta>0, f>0 stretches) lower it.
import subprocess, math
from concurrent.futures import ThreadPoolExecutor
def pred(a,b):
    t=0 if a in(1,2) else math.atan(b*math.tan(math.pi*a/2))
    return math.degrees((math.pi*a/2-t)/(1+a))
jobs=[(2,0,e,0) for e in (.1,.01,.001)]+[(1.5,0,1e-3,0),(1,0,1e-3,0),(1,0,1e-2,0),(.75,0,1e-3,0),(.5,0,1e-3,0),(.5,0,1e-4,0)]
jobs+=[(1.5,1,1e-3,0),(1.5,-1,1e-3,0),(1.5,.5,1e-3,0),(.5,1,1e-4,0),(.5,-1,1e-4,0),(.5,.5,1e-4,0),(.5,-.5,1e-4,0)]
def run(j): 
    lg=26 if j[2]<=1e-3 else 24
    return subprocess.run(['/tmp/k3',*map(str,j),str(lg),'7'],capture_output=True,text=True).stdout.strip()+'  predicted %.3f'%pred(j[0],j[1])
with ThreadPoolExecutor(2) as p:
    for o in p.map(run,jobs): print(o,flush=True)
