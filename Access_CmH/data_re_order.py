import numpy as np
import networkx as nx
import time as tm
import random as rm

try:
    import matplotlib.pyplot as plt
except:
    raise

import winsound
import math
import pdb   #pythn debug    #pdb.set_trace()

import collections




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




f1 = open('result_r1cost.txt','r')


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



f1.close()



print(costRy)
print(costRLTy)
print(costERLTy)
print(costCmHy)

#*****************************************  data write to file
f = open('result_reorder.txt','w')

#f.write("--------------------------------------\n")
#f.write("  k  |  R-RIM   | RLT-RIM  |   SCME \n")
#f.write("--------------------------------------\n")

for i in range(len(kx)):
     f.write("%4d   %7.4f   %7.4f   %7.4f  \n"%(kx[i],costRy[i], costRLTy[i], costERLTy[i] ) )

f.close()



ls_v = '-'
lw_v = 1.5
ms_v = 10
md_v = 1



fig, ax = plt.subplots()
ax.plot(kx, costRy, color = 'r', marker = '^',ls=ls_v, lw = lw_v, label = 'R-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, costRLTy,color = 'b', marker = 'd',ls=ls_v, lw = lw_v, label = 'RLT-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, costERLTy,color = 'm', marker = '*',ls=ls_v, lw = lw_v, label = 'ERLT-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
#ax.plot(kx, costSCMEy,color = 'g', marker = 'o',ls=ls_v, lw = lw_v, label = 'CMCE', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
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
#plt.ylim(0,11)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Target set size, $k$', fontsize = 22)
plt.ylabel(r'Seeding Cost($\times 100$)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

plt.savefig('scme_fc.eps', format='eps', dpi=3600)
plt.show()
#***********************************************************    2






frequency = 2200  # Set Frequency To 2500 Hertz
duration = 10  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)