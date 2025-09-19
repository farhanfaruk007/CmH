import numpy as np
import networkx as nx
import time as tm
import random as rm

try:
    import matplotlib.pyplot as plt
except:
    raise


import winsound
import matplotlib.patches as mpatches


kx = []
costRy = []
costRLTy = []
costSCMEy = []





timeRy = []
timeRLTy = []
timeSCMEy = []







ls_v = '-'
lw_v = 1.5
ms_v = 8
markeredgewidth_v = 1
md_v = 1




"""

f1 = open('th_ercost.txt','r')
f2 = open('th_ertime.txt','r')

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
        
        
"""        

"""
f3 = open('zertime_k.txt','a+')

#f3.write(costRy)
f3.writelines(["%s\n" % item  for item in costRy])
f3.writelines(["%s\n" % item  for item in costRLTy])
f3.writelines(["%s\n" % item  for item in costSCMEy])
f3.close()
"""

print("\n*********************************************************")
print("\n                 Erdos Renyi Result")
print("\n*********************************************************")



kx = []

#activeRy = []
#activeRLTy = []
#activeKy = []




#



kx = np.zeros(len(kx))
activeRy = np.zeros(len(kx))
activeRLTy = np.zeros(len(kx))
activeKy = np.zeros(len(kx))


kx = np.arange(0.1, 0.52,0.10)
#kx          =   [   0.1,    0.2,   0.3,    0.4,     0.5]

activeRy =      [  96.0,  87.0,   84.0,  81.0,  78.0 ]





activeRLTy =    [  100.0, 98.0,   94.0,   91.5,    86.5]
#activeKy =    [  100.0, 98.0,   96.0,   91.5,    95.5]

print(kx)
print(activeRy)
print(activeRLTy)




w = 0.017

#fig, ax = plt.subplots()


#fig = plt.figure()
#ax = plt.subplot(111)

plt.figure(figsize=(6, 4))




plt.bar(kx-w, activeRy,color='m',align='center', width=w,label = 'R-RIM')
plt.bar(kx,     activeRLTy,color='b',align='center', width=w,label = 'RLT-RIM')
plt.bar(kx+w, activeRLTy,color='r',align='center', width=w,label = 'KRIM')

plt.xlabel(r'Threshold, $\theta_v$', fontsize = 16)
plt.ylabel(r'Activation rate, $\eta$ ($\%$)', fontsize = 16)
#plt.legend(loc='best', fontsize = 13)

#plt.title('Legend inside')
plt.legend(loc='upper center', fontsize = 12, bbox_to_anchor=(0.5, 1.00), shadow=True, ncol=3)


#ax.autoscale(tight=True)

plt.xlim(.05, 0.55)
plt.ylim(0,119)
#plt.grid(alpha = 0.9, linestyle='dotted')

plt.grid()

plt.rcParams.update({'font.size': 12})

plt.savefig('eac.eps', format='eps', dpi=3600)   # ec = cost for epinions data
plt.show()
    









"""
#ax.grid(True)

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
    label.set_fontsize('large')


plt.autoscale(tight=True)








patterns = [ "/", "+", "x"]



w = 0.04


ky_size = len(kx)


for i in range(ky_size):
  
    print(kx[i])
    print(activeRy[i])
    print(activeRLTy[i])
    
    
    
    
        
    
    if i == 0:
       a =  ax.bar(kx[i]-0.005, activeRy[i],width=w,color='m',align='center',label = 'R')
       b = ax.bar(kx[i]-0.005, activeRLTy[i],width=w,color='g',align='center',label = 'RLT')
       c =  ax.bar(kx[i]+0.015, activeKy[i],width=w,color='r',align='center',label = 'RLT')
    else:
        
        a = ax.bar(kx[i]- 0.04, activeRy[i], width=w,color='g',align='center', edgecolor = 'black',hatch=patterns[0])
        b = ax.bar(kx[i] , activeRLTy[i],width=w,color='b',align='center', edgecolor = 'black',hatch=patterns[1])
        c = ax.bar(kx[i] + 0.04, activeKy[i],width=w,color='r',align='center', edgecolor = 'black',hatch=patterns[2])

ax.autoscale(tight=True)
plt.xlim(.035, 0.65)
plt.ylim(0,120)


#plt.autoscale(tight=True)

#plt.title(r'Threshold, $\theta_{v}$ VS Active-Inactive ratio'+'\n'+'[Facebook dataset, $n$ =' +'$1000$, $K$ = ' + '$50$]\n')
plt.xlabel(r'Threshold $\theta_v$', fontsize = 16)
plt.ylabel(r'Activation rate ($\eta$)', fontsize = 16)
plt.legend(loc='best', fontsize = 14,handles = [a,b,c])
plt.grid()
plt.show()




"""




frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)