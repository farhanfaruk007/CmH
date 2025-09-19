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
###                                                     Epinions dataset
#**********************************************************************************








f1 = open('ecost.txt','r')
f2 = open('etime.txt','r')

i=0
for line in f1:
    spl = line.strip().split()
    #print (spl)
    if len(spl) == 4:
        p1,q1, r1, s1= spl  
        
        p = float(p1)
        q = float(q1) 
        r = float(r1)
        s = float(s1)


        #print(p,'    ', q,'    ', r,'    ', s)

        kx.append(p)
        
        costRy.append(q)
        costRLTy.append(r)
        costSCMEy.append(s)
        i+=1


#for i in range(len(kx)):
#    costRy[i] = costRy[i] / 100
#    costRLTy[i]    = costRLTy[i] / 100
#    costSCMEy[i]   = costSCMEy[i] / 100



#print ("KX = ",kx)


print("*********************************************************Epinions Result")
print("**********************************************************************")
fig, ax = plt.subplots()
ax.plot(kx, costRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx,  costRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costSCMEy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'KRIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)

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
    label.set_fontsize('xx-large')


plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 22)
plt.ylabel(r'Seeding Cost ($\times 100$)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

plt.savefig('krim_ec.eps', format='eps', dpi=3600)   # ec = cost for epinions data
plt.show()




#***********************************************************    2



for line in f2:
    spl = line.strip().split()

    if len(spl) == 4:
        p1, q1, r1, s1= spl  
        
        
        q = float(q1) 
        r = float(r1)
        s = float(s1)

        
        timeRy.append(q)
        timeRLTy.append(r)
        timeSCMEy.append(s)
        


#for i in range(len(kx)):
#    timeRy[i] = timeRy[i] * 1000
#    timeRLTy[i]    = timeRLTy[i] * 1000
#    timeSCMEy[i]   = timeSCMEy[i] * 1000





fig, ax = plt.subplots()

ax.plot(kx, timeRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeSCMEy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'KRIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)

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
    label.set_fontsize('xx-large')



plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 22)
plt.ylabel('Running time (ms)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)

plt.tight_layout()


plt.savefig('krim_et.eps', format='eps', dpi=3600)    #   et = time for epinion data
plt.show()







#**********************************************************************************
###                                                     Facebook dataset
#**********************************************************************************

kx = []
costRy = []
costRLTy = []
costSCMEy = []



timeRy = []
timeRLTy = []
timeSCMEy = []





f1 = open('fcost.txt','r')
f2 = open('ftime.txt','r')

i=0
for line in f1:
    spl = line.strip().split()
    #print (spl)
    if len(spl) == 4:
        p1,q1, r1, s1= spl  
        
        p = float(p1)
        q = float(q1) 
        r = float(r1)
        s = float(s1)


        #print(p,'    ', q,'    ', r,'    ', s)

        kx.append(p)
        
        costRy.append(q)
        costRLTy.append(r)
        costSCMEy.append(s)
        i+=1


for i in range(len(kx)):
    costRy[i] = costRy[i] / 100
    costRLTy[i]    = costRLTy[i] / 100
    costSCMEy[i]   = costSCMEy[i] / 100



#print ("KX = ",kx)

#print("Facebook Result")
print("*********************************************************  Facebook Result")
print("**********************************************************************")



fig, ax = plt.subplots()

ax.plot(kx, costRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costSCMEy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'KRIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)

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
    label.set_fontsize('xx-large')


plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 22)
plt.ylabel(r'Seeding Cost ($\times 100$)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

plt.savefig('krim_fc.eps', format='eps', dpi=3600)   #   fc = cost for Facebook data
plt.show()




#***********************************************************    2



for line in f2:
    spl = line.strip().split()

    if len(spl) == 4:
        p1, q1, r1, s1= spl  
        
        
        q = float(q1) 
        r = float(r1)
        s = float(s1)

        
        timeRy.append(q)
        timeRLTy.append(r)
        timeSCMEy.append(s)
        


for i in range(len(kx)):
    timeRy[i] = timeRy[i] * 1000
    timeRLTy[i]    = timeRLTy[i] * 1000
    timeSCMEy[i]   = timeSCMEy[i] * 1000



f1.close()
f2.close()


fig, ax = plt.subplots()

ax.plot(kx, timeRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeSCMEy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'KRIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)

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
    label.set_fontsize('xx-large')



plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 22)
plt.ylabel('Running time (ms)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)

plt.tight_layout()


plt.savefig('krim_ft.eps', format='eps', dpi=3600)   #   ft = time for Facebook data
plt.show()



#**********************************************************************************
###                                                      Wiki dataset
#**********************************************************************************


kx = []
costRy = []
costRLTy = []
costSCMEy = []



timeRy = []
timeRLTy = []
timeSCMEy = []




f1 = open('wcost.txt','r')
f2 = open('wtime.txt','r')

i=0
for line in f1:
    spl = line.strip().split()
    #print (spl)
    if len(spl) == 4:
        p1,q1, r1, s1= spl  
        
        p = float(p1)
        q = float(q1) 
        r = float(r1)
        s = float(s1)


       # print(p,'    ', q,'    ', r,'    ', s)

        kx.append(p)
        
        costRy.append(q)
        costRLTy.append(r)
        costSCMEy.append(s)
        i+=1

"""
for i in range(len(kx)):
    costRy[i] = costRy[i] / 100
    costRLTy[i]    = costRLTy[i] / 100
    costSCMEy[i]   = costSCMEy[i] / 100

"""

#print ("KX = ",kx)


print("**************************************************                   Wiki Result")
print("***********************************************************")

fig, ax = plt.subplots()

ax.plot(kx, costRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, costSCMEy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'KRIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)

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
    label.set_fontsize('xx-large')


plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 22)
plt.ylabel(r'Seeding Cost ($\times 100$)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

plt.savefig('krim_wc.eps', format='eps', dpi=3600)  #   wc = cost for wiki data
plt.show()




#***********************************************************    2



for line in f2:
    spl = line.strip().split()

    if len(spl) == 4:
        p1, q1, r1, s1= spl  
        
        
        q = float(q1) 
        r = float(r1)
        s = float(s1)

        
        timeRy.append(q)
        timeRLTy.append(r)
        timeSCMEy.append(s)
        
"""

for i in range(len(kx)):
    timeRy[i] = timeRy[i] * 1000
    timeRLTy[i]    = timeRLTy[i] * 1000
    timeSCMEy[i]   = timeSCMEy[i] * 1000

"""

f1.close()
f2.close()


fig, ax = plt.subplots()

ax.plot(kx, timeRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeSCMEy,color = 'g', marker = 'o',ls=ls_val, lw = lw_val, label = 'KRIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)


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
    label.set_fontsize('xx-large')



plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 22)
plt.ylabel('Running time (ms)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)

plt.tight_layout()


plt.savefig('krim_wt.eps', format='eps', dpi=3600)   #   wt = time for wiki data
plt.show()



frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)