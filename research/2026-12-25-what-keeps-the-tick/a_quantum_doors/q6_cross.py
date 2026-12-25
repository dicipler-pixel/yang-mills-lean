# SCRIPT: q6_cross.py   arrow rooms, two narrow loops W x W with doors z and x (disagree): where does the tick die? also turn the doors to agree (z,z)
from q4 import show
P,Z,X='+++','--+','+--'
for be in(.3,.4,.6,.7): show(3,2,2,16,32,be,Z,X,P,sw=1500)
for L in(8,32): show(3,2,2,L,32,.6,Z,X,P,sw=1500)
for be in(.3,.4): show(3,2,2,16,32,be,P,P,P,sw=1500)
for be in(.3,.4): show(3,4,4,16,32,be,Z,X,P,sw=1000)
for be in(.3,.4): show(3,4,4,16,32,be,P,P,P,sw=1000)
