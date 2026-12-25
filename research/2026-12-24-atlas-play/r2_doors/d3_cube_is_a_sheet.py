# SCRIPT: d3_cube_is_a_sheet.py
# Claim: a field constant along (1,1,1) in the L^3 solid with doors z,x,y is L copies of the triangle sheet with doors.
# Allowed because walking (L,L,L) meets RZ RX RY = 1. Compare free cube minimum with L times the triangle floor.
exec(open('../r2_doors/d0_engine.py').read())
print('RZ RX RY = 1:',np.allclose(RZ@RX@RY,I3))
def cube(L):
    D=[RZ,RX,RY];I=[];J=[];R=[]
    for x in range(L):
        for y in range(L):
            for z in range(L):
                for a in range(3):
                    q=[x,y,z];q[a]+=1;r=I3
                    if q[a]==L:q[a]=0;r=D[a]
                    I.append((x*L+y)*L+z);J.append((q[0]*L+q[1])*L+q[2]);R.append(r)
    return L**3,np.array(I),np.array(J),np.array(R)
for L in (2,3,4,5,6,7,8):
    t=floor(sheet('tri',L,L),4,L)[0][0]
    o=floor(cube(L),12 if L<=6 else 8,L)
    n=o[0][1].reshape(L,L,L,3)
    d=np.abs(n[1:,1:,1:]-n[:-1,:-1,:-1]).max()
    dirs=[np.abs(n[1:,1:,1:]-n[:-1,:-1,:-1]).max(),np.abs(n[1:,1:,:-1]-n[:-1,:-1,1:]).max(),np.abs(n[1:,:-1,1:]-n[:-1,1:,:-1]).max(),np.abs(n[:-1,1:,1:]-n[1:,:-1,:-1]).max()]
    print(L,'triangle sheet %.6f'%t,'cube per layer, all starts',np.round([q[0]/L for q in o],4),'change along the four long diagonals',np.round(dirs,5),flush=True)
