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



ls_val = ':'
lw_val = 1.4
ms_val = 4.5
markeredgewidth_val = 1



data = 18
label = 20
legend = 16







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




f1 = open('result_wkcost.txt','r')
f2 = open('result_wktime.txt','r')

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

for i in range(len(kx)):
    costRy[i] = costRy[i] / 10
    costRLTy[i]    = costRLTy[i] / 10
    costERLTy[i]    = costERLTy[i] / 10
    costCmHy[i]   = costCmHy[i] / 10



#print ("KX = ",kx)

#print("Facebook Result")
    
print("\n\n**********************************************************************")
print("                     Wiki-Vote Result")
print("**********************************************************************")


"""
print(kx)
print("**********************************************************************")
print(costRy)
print("**********************************************************************")
print(costRLTy)
print("**********************************************************************")
print(costERLTy)
print("**********************************************************************")
print(costCmHy)
"""



kx = np.arange(0,102,4)

fig, ax = plt.subplots(figsize=(5, 4.5))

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
    label.set_fontsize(16)


plt.autoscale(tight=True)

#plt.xlim(0,101)
plt.ylim(0,3.75)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 16)
plt.ylabel(r'Seeding Cost ($\times 10^2$)', fontsize = 16)
plt.legend(loc='upper left', fontsize = 14)   #   
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

#plt.savefig('cmh_shc.eps', format='eps', dpi=3600)   #   fc = cost for Facebook data
plt.savefig('cmh_wc.pdf', format='pdf', dpi=3600)   #   fc = cost for Facebook data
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
    timeRy[i] = timeRy[i] /10
    timeRLTy[i]    = timeRLTy[i]/10
    timeERLTy[i]    = timeERLTy[i] / 10
    timeCmHy[i]   = timeCmHy[i] / 10



f1.close()
f2.close()



fig, ax = plt.subplots(figsize=(5, 4.5))

ax.plot(kx, timeRy, color = 'r', marker = '^',ls=ls_val, lw = lw_val, label = 'R-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls=ls_val, lw = lw_val, label = 'RLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
ax.plot(kx, timeERLTy,color = 'm', marker = 'v',ls=ls_val, lw = lw_val, label = 'ERLT-RIM', markerfacecolor="None", ms = ms_val, markeredgewidth=markeredgewidth_val)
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
    label.set_fontsize(16)



plt.autoscale(tight=True)

#plt.xlim(0, 101)
plt.ylim(0, 0.90)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Seed set size, $k$', fontsize = 16)
plt.ylabel('Running time (s)', fontsize = 16)
plt.legend(loc='upper left', fontsize = 14)           #   upper left

plt.tight_layout()


#plt.savefig('cmh_sht.eps', format='eps', dpi=3600)   #   ft = time for Facebook data
plt.savefig('cmh_wt.pdf', format='pdf', dpi=3600)   #   ft = time for Facebook data
plt.show()



frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)