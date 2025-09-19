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







def hop_by_hop(g,S):
    gamma1 = gamma = set()
    
    for v in S:                 # for every target node
        th = rm.uniform(0.4,0.9)
        
        th = 0.3
        
        hop1neigbor = set(g.predecessors(v))
         
        inf = 0.0
        while len(hop1neigbor) > 0:         # for neighbors to have influence >= theta
            
            u = rm.choice(list(hop1neigbor))
            hop1neigbor = hop1neigbor - {u}
            
            w_uv = 1.0 / g.out_degree(u) 
            inf = inf + w_uv
                          
            gamma1 = gamma1 | {u}
            
            
            if inf >= th:
                break
                        
           
        gamma = gamma | gamma1
        
    return gamma





def RLT_RIM(g,S):
 
    gamma1 = hop_by_hop(g,S)
    
    gamma2 =  hop_by_hop(g,gamma1)       
    
    gamma =  gamma1 | gamma2   
    
    
    return len(gamma)




def R_RIM(g,S):
    

    inn =  set()
    for u in S:
        p = set(g.predecessors(u))
        inn = inn | p
        


    inn2 =  set()

    for u in inn:
        p =  set(g.predecessors(u))
        inn2 = inn2 | p
     

    inn2 = inn2 | inn
    
    if (len(inn2) != 0):
        p = rm.randint(1, len(inn2))
        sig = rm.sample(inn2,p)
        
        sigma = set(sig) | set(sig)

      
        return len(sigma)                                             

    else:
       
        return 0








def find_active_set(g,u):
    
    th = rm.uniform(0.01,0.2)
    #print("Th =",th)
    
    th = 0.3
    candidate1 = set(g.predecessors(u))    # #first hop in-neighbors
    #print("\t\tStarting current space = ", sorted(candidate1), "= ", len(candidate1))
        
    # for neighbors to have influence >= theta        
    inf = 0.0
    active_set = set()   #EMPTY SET
    
    candidate = candidate1   # for not loosing the candidate nodes
    
    while len(candidate) > 0:               # if 1 st hop set is not empty
        
        if inf >= th:             # if v is activated   
            break
                
        w = rm.choice(list(candidate))      # select 1 node w randomly
        #print("w = ",w)
        
            
        w_uv = 1.0 / g.out_degree(w)         # find w_{uv}
        #print("W_uv = ",w_uv)

        inf = inf + w_uv      # agregated influence 
        #print("Total inf = ",inf)

        active_set = active_set | {w}                # include in cost set
        
        candidate = candidate - {w}       # selected node in not considered next time
        
    #print("Active nodes = ", sorted(active_set), "= ", len(active_set))                
    #print("Current Space after removing active nodes = ", sorted(candidate), "= ", len(candidate))                
    return active_set

def T_RLT_hop_neighbors(g,v,T):
    
    Del_v = {v}   #EMPTY SET
    #print("Seed v = ",v)
    #T=3
    #pdb.set_trace()
    
    inn_t = {v} # v is included
    
    for t in range(T):     # for every hop 
        
        #print("\n\nt = ",t, "\n*********\n*********")
        
        Del_vt = set()
        #print("\n\nCurrent Seed Set, inn_t = ", sorted(inn_t), "= ", len(inn_t))                                
        for u in inn_t:  
        
            
            #print("\n\tCurrent Seed node, u = ", u)                                
        
            active_set = find_active_set(g,u)
        
            #print("\t\tNode = ", u, "is Activated by = ", sorted(active_set), "= ", len(active_set))            
            
            Del_vt = Del_vt | active_set      # combine activated in-neighbors of all v   
            
            
            #gamma = gamma | active_set        
            
            
            #print("\nTotal Activated in this hops = ", sorted(gamma2), "= ", len(gamma2))
        inn_t = Del_vt  
        #print("\nHOP Total Node with",v," = ", sorted(Del_vt), "= ", len(Del_vt))
        
        #print("\nGrand Total Node with",v," = ", sorted(Del_vt), "= ", len(Del_vt))
        Del_v = Del_v | Del_vt
        #print("\nGrand Total Node with",v," = ", sorted(Del_v), "= ", len(Del_v))
    return Del_v


def T_ERLT_hop_neighbors(g,v,T):
    
    Del_v = {v}   #EMPTY SET
    #print("Seed v = ",v)
    #T=3
    #pdb.set_trace()
    
    inn_t = {v} # v is included
    
    for t in range(T):     # for every hop 
        
        #print("\n\nt = ",t, "\n*********\n*********")
        
        Del_vt = set()
        #print("\n\nCurrent Seed Set, inn_t = ", sorted(inn_t), "= ", len(inn_t))                                
        for u in inn_t:  
        
            
            #print("\n\tCurrent Seed node, u = ", u)                                
        
            active_set = find_active_set(g,u)
        
            #print("\t\tNode = ", u, "is Activated by = ", sorted(active_set), "= ", len(active_set))            
            
            Del_vt = Del_vt | active_set      # combine activated in-neighbors of all v   
            
            
        inn_t = Del_vt  
        #print("\n\nCurrent Seed(before) Set, inn_t = ", sorted(inn_t), "= ", len(inn_t))                                
        inn_t = inn_t - Del_v   # considers all ready activated 
        #print("\n\nCurrent Seed(after) Set, inn_t = ", sorted(inn_t), "= ", len(inn_t))                                
        
        #print("\nHOP Total Node with",v," = ", sorted(Del_vt), "= ", len(Del_vt))
        
        Del_v = Del_v | Del_vt
        #print("\nGRAND TOTAL with",v," = ", sorted(Del_v), "= ", len(Del_v))
    return Del_v


def ERLT_RIM(g,S,T):
    #T = 10
    #S = {625}
    Del_S = set()
    
    for v in S:
        
        Del_S = Del_S | T_ERLT_hop_neighbors(g,v,T)
    
        #print ("\nERLT Del_S = ",sorted(Del_S), "=",len(Del_S))
      
    return len(Del_S)   

















k = 4

g = nx.DiGraph()



f = open('r500.txt', 'r+')

#f_call.txt N = 4,039 E= 88,233

j = 0
for line in f:
    spl = line.strip().split()
    #(p,q) = (int(i) for i in line.strip().split())
    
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




MC = 5000
kx = np.arange(0,102,4)
costRy = np.zeros(len(kx))
costRLTy = np.zeros(len(kx))
costERLTy = np.zeros(len(kx))

activey= np.zeros(len(kx))

timeRy = np.zeros(len(kx))
timeRLTy = np.zeros(len(kx))

timeERLTy = np.zeros(len(kx))


kx_size = 0

#*************************  R_RIM

for k in kx:
    print ("R-RIM, k = ", k)
    S = rm.sample(g.nodes(),k)
    #print S
 
    start_time = tm.time()
    time = 0.0
    cost = 0.0
    for i in range(MC):
        
        cost = cost + R_RIM(g,S)

        end_time = tm.time()
        time = time + (end_time - start_time)
   
    costRy[kx_size] = cost / (MC)
    timeRy[kx_size] = time*100 / MC 
    kx_size += 1         
    
    
#*************************  RLT_RIM    
kx_size = 0    

for k in kx:
    print ("RLT-RIM, k = ", k)
    S = rm.sample(g.nodes(),k)
    
 
    start_time = tm.time()
    time = 0.0
    cost = 0.0
    for i in range(MC):
        
        cost = cost + RLT_RIM(g,S)

        end_time = tm.time()
        time = time + (end_time - start_time)
   
    costRLTy[kx_size] = cost / (MC)
    timeRLTy[kx_size] = time*100 / MC 
    kx_size += 1         
    

#*************************  ERLT_RIM    

kx_size = 0    
T = 2

for k in kx:
    print ("ERLT-RIM, k = ", k)
    S = rm.sample(g.nodes(),k)
    
 
    start_time = tm.time()
    time = 0.0
    cost = 0.0
    for i in range(MC):
        
        cost = cost + ERLT_RIM(g,S,T)

        end_time = tm.time()
        time = time + (end_time - start_time)
   
    costERLTy[kx_size] = cost / (MC)
    timeERLTy[kx_size] = time*100 / MC 
    kx_size += 1         
    

     

print ("N = ", N)
print ("E = ", E)
    
#***********************************************************   1
#fig, ax = plt.subplots()

"""
plt.plot(kx,costRy, color = 'r', marker = '2',ls='--', lw = 3.0, label = 'R-RIM')
plt.plot(kx,costRLTy, color = 'b', marker = '1',ls='--', lw = 3.0, label = 'RLT-RIM')
plt.plot(kx,costERLTy, color = 'g', marker = '1',ls='--', lw = 3.0, label = 'ERLT-RIM')

plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Target set size, $k$', fontsize = 20)
plt.ylabel(r'Opportunity Cost $(K)$', fontsize = 20)
plt.legend(loc='best', fontsize = 16)
plt.grid()
#plt.tight_layout()


plt.savefig('tc.eps', format='eps', dpi=1500)
plt.show()
#***********************************************************    2

plt.plot(kx,timeRy, color = 'r', marker = '2',ls='--', lw = 3.0, label = 'R-RIM')
plt.plot(kx,timeRLTy, color = 'b', marker = '1',ls='--', lw = 3.0, label = 'RLT-RIM')
plt.plot(kx,timeERLTy, color = 'g', marker = '1',ls='--', lw = 3.0, label = 'ERLT-RIM')


plt.autoscale(tight=True)

#plt.xlim(1,100)
#plt.ylim(0,4000)
#plt.title(r'Threshold, $\theta_v$ VS Opportunity cost, $\sigma(S)$'+'\n [$K$ = ' + '$50$, $n$ = $1000$, Epinions dataset]\n')
plt.xlabel(r'Target set $(S)$ size, $k$', fontsize = 20)
plt.ylabel(r'Running time (Sec)', fontsize = 20)
plt.legend(loc='best', fontsize = 16)
plt.grid()
#plt.tight_layout()


plt.savefig('tt.eps', format='eps', dpi=1500)
plt.show()

"""



#*****************************************  data write to file
f = open('result_r2cost.txt','w')

#f.write("--------------------------------------\n")
#f.write("  k  |  R-RIM   | RLT-RIM  |   SCME \n")
#f.write("--------------------------------------\n")

for i in range(len(kx)):
     f.write("%4d   %7.4f   %7.4f   %7.4f  \n"%(kx[i],costRy[i], costRLTy[i], costERLTy[i] ) )

f.close()


f = open('result_r2time.txt','w')

for i in range(len(kx)):
     f.write("%4d   %7.4f   %7.4f   %7.4f\n"%(kx[i],timeRy[i], timeRLTy[i], timeERLTy[i] ) )
     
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







fig, ax = plt.subplots()
ax.plot(kx, timeRy, color = 'r', marker = '^',ls=ls_v, lw = lw_v, label = 'R-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, timeRLTy,color = 'b', marker = 'd',ls=ls_v, lw = lw_v, label = 'RLT-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, timeERLTy,color = 'm', marker = '*',ls=ls_v, lw = lw_v, label = 'ERLT-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
#ax.plot(kx, timeSCMEy,color = 'g', marker = 'o',ls=ls_v, lw = lw_v, label = 'CMCE', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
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
plt.xlabel(r'Target set size, $k$', fontsize = 22)
plt.ylabel('Running time (ms)', fontsize = 22)
plt.legend(loc='best', fontsize = 16)

plt.tight_layout()


plt.savefig('scme_ft.eps', format='eps', dpi=3600)
plt.show()


frequency = 2200  # Set Frequency To 2500 Hertz
duration = 10  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)