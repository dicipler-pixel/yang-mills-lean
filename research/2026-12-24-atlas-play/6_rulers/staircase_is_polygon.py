# SCRIPT: staircase_is_polygon
# Is Kozlov's staircase seed (-1 on edges odd p < even q) the same two-graph as "triangle holds the centre" on a regular odd polygon?
import itertools
for k in (3,5,7,9):
    st={(u,v,w) for u,v,w in itertools.combinations(range(k),3) if sum(a%2==1 and b%2==0 for a,b in ((u,v),(u,w),(v,w)))%2}
    poly=set()
    for u,v,w in itertools.combinations(range(k),3):
        if max(v-u,w-v,k-w+u)<k/2: poly.add((u,v,w))
    found=None
    for perm in itertools.permutations(range(k)):
        if all(tuple(sorted(perm[x] for x in t)) in poly for t in st) and len(st)==len(poly): found=perm; break
    print('k=%d staircase odd triples=%d polygon=%d relabelling vertex->corner: %s'%(k,len(st),len(poly),found))
