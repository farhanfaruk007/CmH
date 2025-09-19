import numpy as np
import networkx as nx
import time as tm
import random as rm

try:
    import matplotlib.pyplot as plt
except:
    raise


import winsound


kx = []
costRy = []
costRLTy = []
costSCMEy = []



timeRy = []
timeRLTy = []
timeSCMEy = []




ls_val = '-'
lw_val = 1.5
ms_val = 10
markeredgewidth_val = 1






#**********************************************************************************
###                                                     Facebook dataset
#**********************************************************************************

kx = []
costRy = []
costRLTy = []
costERLTy = []
costCmHy = []



timeRy = []
timeRLTy = []
timeERLTy = []
timeCmHy = []




f1 = open('result_fcost.txt','r')
f2 = open('result_ftime.txt','r')

i=0
for line in f1:
    spl = line.strip().split()
    #print (spl)
    if len(spl) == 5:
        p1,q1, r1, s1, t1= spl  
        
        p = float(p1)
        q = float(q1) 
        r = float(r1)
        s = float(s1)
        t = float(t1)

        #print(p,'    ', q,'    ', r,'    ', s)

        kx.append(p)
        
        costRy.append(q)
        costRLTy.append(r)
        costERLTy.append(s)
        costCmHy.append(t)
        i+=1

"""
for i in range(len(kx)):
    costRy[i] = costRy[i] / 100
    costRLTy[i]    = costRLTy[i] / 100
    costSCMEy[i]   = costSCMEy[i] / 100

"""

#print ("KX = ",kx)

#print("Facebook Result")
print("*********************************************************  Facebook Result")
print("**********************************************************************")



#print(kx)
#print(costRy)
#print(costRLTy)
#print(costERLTy)
#print(costCmHy)


fig, ax = plt.subplots()

ax.plot(kx, costRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costERLTy,color = 'm', marker = 'v',ls=ls_val, lw = lw_val, label = 'ERLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costCmHy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'CmH', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.grid(True)

ticklines = ax.get_xticklines() + ax.get_yticklines()
gridlines = ax.get_xgridlines() 
ticklabels = ax.get_xticklabels() + ax.get_yticklabels()

for line in ticklines:
    line.set_linewidth(3)


for line in gridlines:
    line.set_linestyle('-')
    
for line in gridlines:
    line.set_linestyle('-')

for label in ticklabels:
    label.set_color('black')
    label.set_fontsize(21)


# 'xx-large' = 

plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 24)
plt.ylabel(r'Seeding Cost ($10^2$)', fontsize = 24)
plt.legend(loc='best', fontsize = 18)
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

plt.savefig('CmH_fc.eps', format='eps', dpi=3600)   #   fc = cost for Facebook data
plt.savefig('CmH_fc.pdf', format='pdf', dpi=3600)   #   fc = cost for Facebook data
plt.show()




#***********************************************************    2



for line in f2:
    spl = line.strip().split()

    if len(spl) == 5:
        p1, q1, r1, s1, t1 = spl  
        
        
        q = float(q1) 
        r = float(r1)
        s = float(s1)
        t = float(t1)
        
        timeRy.append(q)
        timeRLTy.append(r)
        timeERLTy.append(s)
        timeCmHy.append(t)
        


for i in range(len(kx)):
    timeRy[i] = timeRy[i] /1000
    timeRLTy[i]    = timeRLTy[i]/1000 
    timeERLTy[i]    = timeERLTy[i] / 1000
    timeCmHy[i]   = timeCmHy[i] / 1000



f1.close()
f2.close()



fig, ax = plt.subplots()

ax.plot(kx, timeRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeERLTy,color = 'm', marker = 'd',ls=ls_val, lw = lw_val, label = 'ERLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeCmHy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'CmH', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)

ax.grid(True)

ticklines = ax.get_xticklines() + ax.get_yticklines()
gridlines = ax.get_xgridlines() 
ticklabels = ax.get_xticklabels() + ax.get_yticklabels()

for line in ticklines:
    line.set_linewidth(3)


for line in gridlines:
    line.set_linestyle('-')
    
for line in gridlines:
    line.set_linestyle('-')

for label in ticklabels:
    label.set_color('black')
    label.set_fontsize(21)



plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 24)
plt.ylabel('Running time (s)', fontsize = 24)
plt.legend(loc='best', fontsize = 18)

plt.tight_layout()


plt.savefig('CmH_ft.eps', format='eps', dpi=3600)   #   ft = time for Facebook data
plt.savefig('CmH_ft.pdf', format='pdf', dpi=3600)   #   ft = time for Facebook data
plt.show()



frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)