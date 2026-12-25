# SCRIPT: s2_run
exec(open('s2_sheet.py').read())
report('row check',1,3 if False else 2,80,.04,nb=20,per=20000)  # note: Ly=2 periodic counts its link twice
for l,per in ((3,4000),(4,3000),(6,1200),(8,700),(12,300)): report('sheet',l,l,80,.04,nb=20,per=per,th=1000)
