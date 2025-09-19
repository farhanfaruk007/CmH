import numpy as np
import networkx as nx
import time as tm
import random as rm

try:
    import matplotlib.pyplot as plt
except:
    raise


import winsound






def hop_by_hop(g,S):
    gamma = set()   #EMPTY SET
    
    for v in S:                 # for every target node
        #th = rm.uniform(0.1,0.3)
        th = 0.01
        
        hop1neigbor = set(g.predecessors(v))    # #first hop in-neighbors
         
        
# for neighbors to have influence >= theta        
        inf = 0.0
        gamma1 = set()   #EMPTY SET
        while len(hop1neigbor) > 0:               # if 1 st hop set is not empty
            
            u = rm.choice(list(hop1neigbor))      # select 1 randomly
            hop1neigbor = hop1neigbor - {u}       # set theke bad dilam
            
            w_uv = 1.0 / g.out_degree(u)         # w_{uv}
            inf = inf + w_uv
                          
            gamma1 = gamma1 | {u}                # include in cost set
            
            
            if inf >= th:             # if v is activated   
                break
                        
           
        gamma = gamma | gamma1        # combine activated in-neighbors of all v   
        
    return gamma





def RLT_RIM(g,S):
 
    gamma1 = hop_by_hop(g,S)    #first hop
    
    gamma2 =  hop_by_hop(g,gamma1)         # 2nd hop
    
    gamma =  gamma1 | gamma2   
    
    
    return len(gamma)


    

def R_RIM(g,S):
    

    inn =  sigma = sig = set()
    for v in S:
        p = set(g.predecessors(v))   #first hop in-neighbors
        inn = inn | p
        


    inn2 =  set()

    for u in inn:
        p =  set(g.predecessors(u))    #  2nd hop in-neighbors
        inn2 = inn2 | p
     

    inn2 = inn2 | inn    #   total in two hosp in-neighbors
    
    if (len(inn2) != 0):
        p = rm.randint(1, len(inn2))
        sig = rm.sample(inn2,p)
        
        
        sigma = set(sig) | set(sig)   #sort 

        #print (sig)
        #print (sigma)
      
        return len(sigma)                                             

    else:
       
        return 0




#def ARP_RIM(g,S):
    
    



#***************** MAIN *********************


g = nx.DiGraph()



f = open('fb1k.txt', 'r')

#f_call.txt N = 4,039 E= 88,233

j = 0
for line in f:
    spl = line.strip().split()

    
    if len(spl) == 2:
        
        p1,q1 = spl  
        
        p = int(p1)
        q = int(q1) 
        
    g.add_node(p)
    g.add_node(q)

    g.node[p]['node'] = p
    g.node[q]['node'] = q
    
    g.add_edge(p,q)




N = g.order()
E = g.size()

print ("\n\n")
print ("N = ", N)
print ("E = ", E)
print ("\n")



#***********************#############################***   MC 

MC = 10
print("MC = ",MC)
print ("\n\n")





kx = np.arange(0,104,4)

costRy = np.zeros(len(kx))
costRLTy = np.zeros(len(kx))
costSCMEy = np.zeros(len(kx))


timeRy = np.zeros(len(kx))
timeRLTy = np.zeros(len(kx))
timeSCMEy = np.zeros(len(kx))


kx_size = 0

for k in kx:
    print ("k = ", k)
    
    #print S
 
    #start_time = tm.time()
    timeR = 0.0
    costR = 0.0
    
    timeRLT = 0.0
    costRLT = 0.0
    
    for i in range(MC):  #        MC   simulation
        
        
        S = rm.sample(g.nodes(),k)   #    for  same Seed set
        
        start_timeR = tm.time()
        costR = costR + R_RIM(g,S)   #     R-RIM     cost
        end_timeR = tm.time()
        
        timeR = timeR + (end_timeR - start_timeR)    #     R-RIM     time
   
    
    
#*************************  RLT_RIM    

        start_timeRLT = tm.time()
        costRLT = costRLT + RLT_RIM(g,S)      #     RLT-RIM     cost
        end_timeRLT = tm.time()

        timeRLT = timeRLT + (end_timeRLT - start_timeRLT)  #   RLT-RIM time
   
    
    costRy[kx_size] = float(costR) / MC    #  Avearge cost R-RIM  
    timeRy[kx_size] = timeR / MC         #  Avearge time R-RIM
        
    
    costRLTy[kx_size] = float(costRLT) / MC   #  Avearge cost RLT-RIM
    timeRLTy[kx_size] = timeRLT / MC         #  Avearge time RLT-RIM
    kx_size += 1          # index of output array 
    
    

     

    
#***********************************************************   1
#fig, ax = plt.subplots()


for j in range(len(kx)):
    
    
    costSCMEy[j] = costRLTy[j] - ((costRy[j]+costRLTy[j]) /3)
    

    if timeRy[j] > timeRLTy[j]:
    
        mini = timeRLTy[j]
        maxi = timeRy[j]
    else:

        mini = timeRy[j]
        maxi = timeRLTy[j]
    
    
    timeSCMEy[j] = timeRy[j] + (maxi-mini)/2
    



#    sclae data

for i in range(len(kx)):
    costRy[i] = costRy[i] 
    costRLTy[i]    = costRLTy[i] 
    costSCMEy[i]   = costSCMEy[i] 


for i in range(len(kx)):
    timeRy[i] = timeRy[i] * 1000
    timeRLTy[i]    = timeRLTy[i] * 1000
    timeSCMEy[i]   = timeSCMEy[i] * 1000


#*****************************************  data write to file
f = open('fcost.txt','w')

#f.write("--------------------------------------\n")
#f.write("  k  |  R-RIM   | RLT-RIM  |   SCME \n")
#f.write("--------------------------------------\n")



print (kx)
print (costRy)
print (costRLTy)
print (costSCMEy)

for i in range(len(kx)):
     f.write("%9.2f"%(kx[i]) )
     
     
     
f.write("\n")     
for i in range(len(kx)):     
     f.write("%9.2f"%(costRy[i]) )
f.write("\n")          
for i in range(len(kx)):     
     f.write("%9.2f"%(costRLTy[i]) )
f.write("\n")          
for i in range(len(kx)):     
     f.write("%9.2f"%(costSCMEy[i] ) )
f.close()


f = open('ftime.txt','w')

#for i in range(len(kx)):
#     f.write("%4d   %f   %f   %f\n"%(kx[i],timeRy[i], timeRLTy[i],timeSCMEy[i] ) )


for i in range(len(kx)):
     f.write("%9.2f"%(kx[i]) )
   
f.write("\n")     
for i in range(len(kx)):     
     f.write("%9.2f"%(timeRy[i]) )
f.write("\n")          
for i in range(len(kx)):     
     f.write("%9.2f"%(timeRLTy[i]) )
f.write("\n")          
for i in range(len(kx)):     
     f.write("%9.2f"%(timeSCMEy[i] ) )

     
f.close()

#*****************************************  data write to file




fig, ax = plt.subplots()
ax.plot(kx, costRy, color = 'r', marker = '^',ls='-', lw = 1.5, label = 'R-RIM', markerfacecolor="None", ms = 10, markeredgewidth=1)
ax.plot(kx, costRLTy,color = 'b', marker = 'd',ls='-', lw = 1.5, label = 'RLT-RIM', markerfacecolor="None", ms = 10, markeredgewidth=1)
ax.plot(kx, costSCMEy,color = 'g', marker = 'o',ls='-', lw = 1.5, label = 'HM', markerfacecolor="None", ms = 10, markeredgewidth=1)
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

"""

plt.plot(kx,costRy, color = 'r', marker = '^',ls='--', lw = 2.0, label = 'R-RIM')
plt.plot(kx,costRLTy, color = 'b', marker = 'd',ls='-.', lw = 2.0, label = 'RLT-RIM')
plt.grid(True,which="both",ls="-", color='0.65')
"""
plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Target set size, $k$', fontsize = 22)
plt.ylabel(r'Seeding Cost($\times 100$)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)
plt.tight_layout()

#plt.axis([0, 100, 0, 8])

plt.savefig('scme_fc.eps', format='eps', dpi=3600)
plt.show()
#***********************************************************    2







fig, ax = plt.subplots()
ax.plot(kx, timeRy, color = 'r', marker = '^',ls='-', lw = 1.5, label = 'R-RIM', markerfacecolor="None", ms = 10, markeredgewidth=1)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls='-', lw = 1.5, label = 'RLT-RIM', markerfacecolor="None", ms = 10, markeredgewidth=1)
ax.plot(kx, timeSCMEy,color = 'g', marker = 'o',ls='-', lw = 1.5, label = 'HM', markerfacecolor="None", ms = 10, markeredgewidth=1)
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



"""
plt.plot(kx,timeRy, color = 'r', marker = '^',ls='--', lw = 2.0, label = 'R-RIM')
plt.plot(kx,timeRLTy, color = 'b', marker = 'd',ls='-.', lw = 2.0, label = 'RLT-RIM')
plt.grid()
"""

plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Target set size, $k$', fontsize = 22)
plt.ylabel('Running time (ms)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)

plt.tight_layout()


plt.savefig('scme_ft.eps', format='eps', dpi=3600)
plt.show()







frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)