# SCRIPT: k4_step
# H1 again, two time steps, same span of time; reading over 0.4 either side of t = 0.4, 0.6
exec(open('k1_join.py').read().split("if __name__")[0])
for L,d,p in ((16,1,1500),(6,2,650)):
    go('rooms',L,d,0,0,32,.1,p*3,(4,6),4); go('rooms',L,d,0,0,64,.05,p*2,(8,12),8); go('rooms',L,d,0,0,128,.025,p*1,(16,24),16)
