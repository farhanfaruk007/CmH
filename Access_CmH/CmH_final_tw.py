import numpy as np
import networkx as nx
import time as tm
import random as rm

#import linked_list2

try:
    import matplotlib.pyplot as plt
except:
    raise

import winsound
import math
import pdb   #pythn debug    #pdb.set_trace()

import collections



### *******************************************                   R-RIM

def T_hop_neighbors(g,v,T):
    
    new_inn = set()
    
    #pdb.set_trace()
    hop_nodes = marginal_space = {v}   # v is included
    
    
    r_inn = inn = set()
    #print("Seed =",v)    
    
    for t in range(T):
    
        #print("\nTime =",t,"\n**********\n**********")    
        
        
        for u in hop_nodes:
               
            inn = set(g.predecessors(u))   #first hop in-neighbors
            
            r = rm.randint(1, len(inn))
            
            r_inn = set(rm.sample(inn,r))
           
         
            
            #print("\ninn ",u, "=", sorted(inn), "=", len(inn))
            
            #print("Selected r_inn ",u, "=", sorted(r_inn), "=", r,"=",len(r_inn))

            new_inn = new_inn | r_inn
            
        #print("\nNew inn =",sorted(new_inn),"=",len(new_inn))
        
        hop_nodes = set()
        hop_nodes = new_inn
        #print("\nNew selected NExt hop hop_nodes (before remiving duplicate) inn =",sorted(hop_nodes),"=",len(hop_nodes))
        
        hop_nodes = hop_nodes - marginal_space   # remove all ready activated nodes from next hop candidates
        #print("\nNew selected NExt hop hop_nodes (after remiving duplicate) inn =",sorted(hop_nodes),"=",len(hop_nodes))
        
        
        #print("\nMarginal Space (before) =",sorted(marginal_space),"=",len(marginal_space))
        marginal_space = marginal_space | new_inn
        #print("\nMarginal Space (after) =",sorted(marginal_space),"=",len(marginal_space))
        
        
        
        
    return marginal_space        

def R_RIM(g,S,T):
    
    #T = 3
    
    #S = {625}
    
    total_space = set()
    
    
    for v in S:
        
        total_space = total_space | T_hop_neighbors(g,v,T)
    
    if (len(total_space) != 0):
      
        return len(total_space)                                             
    else:
        return 0




### *******************************************                   RLT-RIM



def find_active_set(g,u):
    
    th = rm.uniform(0.01,0.2)
    #print("Th =",th)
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


def RLT_RIM(g,S,T):
    #T = 10
    #S = {625}
    Del_S = set()
    
    for v in S:
        
        Del_S = Del_S | T_RLT_hop_neighbors(g,v,T)
    
        #print ("\nDel_S = ",sorted(Del_S), "=",len(Del_S))
      
    return len(Del_S)   


### *******************************************                   ERLT-RIM
    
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




        
### ****************************************                   SCME/VMCE/CSME

def DEL_U(g,u,T,alpha_val):

    Del_u = {u}    # first u is infected
    
#    pdb.set_trace()
    
    for t in range(T):           # loop for hops  
        
        #print("t = ",t+1, "\n*********")
        
        I = set()
        S_t = set(g.predecessors(u))  #susceptible: in-neighbor of u
        
        #print ("S_t_u = ", S_t, "=", len(S_t))
        
        ite = active = 0
        for w in S_t:    # for all susceptible    
        
            I_u_t = set()
            
            ite +=1 
                
            if w not in Del_u:     # in not already infected
            
                infected = (rm.random() <= alpha_val)  #  check infected
                
                if infected:
                    I_u_t = I_u_t | {w}
                    #print ("Intected = ", w)
                    Del_u = Del_u | {w}
                    active +=1
                    
            I = I | I_u_t
        
        # end of loop w 
        
        #print("Infected I at t = ",t+1, "=", I, " = ", len(I))
        #print ("Total infected, Del_u = ", Del_u, " = ", len(Del_u))
        
        S_t = set()
        for x in I:
            S_t = S_t | set(g.predecessors(x)) 
            #print(S_t)
        #print ("New Susceptible, S_t = ", S_t, " = ", len(S_t))    
    #    End of loop T
    
    #print("\n*********\n   \n*********")
    #print("\n*********\n   End of hop\n*********")
   
    #print ("New Susceptible, S_t = ", S_t, " = ", len(S_t))
    
                    
    #print ("Total infected, Del_u = ", Del_u, " = ", len(Del_u))
    

    return Del_u


def Greedy(cost_u):
        
    m = int(len(cost_u)/2) + 1
    
    #pdb.set_trace()                
    
    Delta_u =  set()

    #print("\n\n**************")
        
    flag = np.zeros(len(cost_u))
    u_size = np.zeros(len(cost_u))
    
    #print("flag = ", flag)
    #print("u_size = ", u_size)   
    
    mini = 10000
    min_index = -1
    
    for i in range(len(cost_u)):
        u_size[i] = len(cost_u[i])
        if (mini > u_size[i]):
            mini = u_size[i]
            min_index = i
            
        

    #print("set_cost = ",u_size)
        
    for i in range(m):
            
        #print("\n Item ",i+1,"\n**************")
        
        #j = min_index(u_size,flag)
        
        #print ("Min index = ",min_index)
        
        flag[min_index] = 1
        u_size[min_index] = 10000
        
        deq = set()
        for item in cost_u[min_index]:
            deq = deq | {item}
            
        Delta_u = Delta_u | deq     
        
        
        #print(i+1, "th min at set = ", min_index+1, "is", deq)
        #print("flag = ", flag)
        #print("u_size = ",u_size)
        
        #pdb.set_trace()   
        mini = 10000
        min_index = -1
        for k in range(len(flag)):
 
            deq2 = deq
            if flag[k] == 0:
                deq1 = set()
                for item in cost_u[k]:
                    deq1 = deq1 | {item}
       
                deq2 = deq2 | deq1
                u_size[k] = len(deq2)
                if (mini > u_size[k]):
                    mini = u_size[k]
                    min_index = k
        #print("New u_size = ",u_size)

    #print("Final cost", Delta_u)
    return Delta_u




def CMCE(g,S,T,alpha_val):

    #k = 1
    #print("Node v = ", S)
    Del_v = Del_S = set()
    
    for v in S:                 #   for  
    
    
        x = set(g.predecessors(v)) | set(g.predecessors(v))
        #print("n^{-1}(v) = ", x)
        Del_v = Del_S = set()
        
        #Del_u = P = set()
    
        #ucost = np.zeros(len(x))
        
        if ( len(x) != 0 ):
    
            #i=0    
            cost_u = []
        
            for u in g.predecessors(v):
                #print("\nNode u = ",u)
                #Del_u = DEL_U(g,u)
            
                Del_u = DEL_U(g,u,T,alpha_val)
            
            
                u_list = collections.deque()

                for x in Del_u:
                    u_list.append(x)
                
                cost_u.append(u_list)
            
            #print ("\nMain Function\nFinal Total infected, Del_u = ", Del_u, " = ", len(Del_u))
        
        
        
            #print("\n\nDEQUE:\n\n",u_list,"=",len(u_list))
        
            #print("\n\nfrom multi DEQUE:\n\n", cost_u[-1],"=",len(cost_u[-1]))
        
            #print(len(u_list))
    
        #print("A")
        
        #****************************     greedy 
        #print("cost_u=",cost_u)
        
        
        
        Del_v = Greedy(cost_u)
        Del_S = Del_S | Del_v
            
        
    #print(len(Delta_u))

    
    return len(Del_S)





#*****************              MAIN          *********************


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


#pdb.set_trace()

N = g.order()
E = g.size()
#nx.draw(g,with_labels=True)

print ("\n\n")
print ("N = ", N)
print ("E = ", E)
print ("\n")


#***********************#############################***   MC 


kx = np.arange(0,51,2)

costRy = np.zeros(len(kx))
costRLTy = np.zeros(len(kx))
costERLTy = np.zeros(len(kx))
costSCMEy = np.zeros(len(kx))


timeRy = np.zeros(len(kx))
timeRLTy = np.zeros(len(kx))
timeERLTy = np.zeros(len(kx))
timeSCMEy = np.zeros(len(kx))


kx_size = 0

alpha_val = 0.1
lambda_val = 1.44
alpha_val_T = 0.00001
     


MC = 100
print("MC = ",MC)

    

T =  int ((1/lambda_val)*(math.log(alpha_val) + 6*math.log(10)   ))
T = 3
print("T =",T)
print ("\n\n")
for k in kx:
    print ("k = ", k)
    
    #print S
 
    #start_time = tm.time()
    timeR = 0.0
    costR = 0.0
    
    timeRLT = 0.0
    costRLT = 0.0

    timeERLT = 0.0
    costERLT = 0.0
    
    
    timeSCME = 0.0
    costSCME = 0.0
    
    for i in range(MC):  #        MC   simulation
        
        S = set(rm.sample(g.nodes(),k))   #    for  same Seed set
        #print("S = ",S)
        
        
#*************************  R_RIM   
         
        start_timeR = tm.time()
        costR = costR +  R_RIM(g,S,T)   #     R-RIM     cost
        end_timeR = tm.time()
        
        timeR = timeR + (end_timeR - start_timeR)    #     R-RIM     time
   
    
    
#*************************  RLT_RIM    

        start_timeRLT = tm.time()
        costRLT = costRLT + RLT_RIM(g,S,T)      #     RLT-RIM     cost
        end_timeRLT = tm.time()

        timeRLT = timeRLT + (end_timeRLT - start_timeRLT)  #   RLT-RIM time
   

#*************************  RLT_RIM    

        start_timeERLT = tm.time()
        costERLT = costERLT + ERLT_RIM(g,S,T)      #     RLT-RIM     cost
        end_timeERLT = tm.time()

        timeERLT = timeERLT + (end_timeERLT - start_timeERLT)  #   RLT-RIM time


    
#*************************  SCME        
        

        start_timeSCME = tm.time()
        costSCME = costSCME + CMCE(g,S,T,alpha_val)   #     R-RIM     cost
        end_timeSCME = tm.time()
        
        timeSCME = timeSCME + (end_timeSCME - start_timeSCME)    #     R-RIM     time

    
    
    costRy[kx_size] = float(costR) / MC    #  Avearge cost R-RIM  
    timeRy[kx_size] = timeR / MC         #  Avearge time R-RIM
        
    
    costRLTy[kx_size] = float(costRLT) / MC   #  Avearge cost RLT-RIM
    timeRLTy[kx_size] = timeRLT / MC         #  Avearge time RLT-RIM
    
    costERLTy[kx_size] = float(costERLT) / MC   #  Avearge cost RLT-RIM
    timeERLTy[kx_size] = timeERLT / MC         #  Avearge time RLT-RIM
   
    
    
    costSCMEy[kx_size] = float(costSCME) / MC    #  Avearge cost R-RIM  
    timeSCMEy[kx_size] = timeSCME / MC         #  Avearge time R-RIM
    
    
    
    kx_size += 1          # index of output array 
    

    
#***********************************************************   1
#fig, ax = plt.subplots()




#    sclae data ===== cost by 100 & time by 1000 (ms)

for i in range(len(kx)):
    costRy[i] = costRy[i] / 100
    costRLTy[i]    = costRLTy[i] / 100
    costERLTy[i]    = costERLTy[i] / 100
    costSCMEy[i]   = costSCMEy[i] / 100


for i in range(len(kx)):
    timeRy[i] = timeRy[i] * 1000
    timeRLTy[i]    = timeRLTy[i] * 1000
    timeERLTy[i]    = timeERLTy[i] * 1000
    timeSCMEy[i]   = timeSCMEy[i] * 1000


#*****************************************  data write to file
f = open('result_fcost.txt','w')

#f.write("--------------------------------------\n")
#f.write("  k  |  R-RIM   | RLT-RIM  |   SCME \n")
#f.write("--------------------------------------\n")

for i in range(len(kx)):
     f.write("%4d   %7.4f   %7.4f   %7.4f  %7.4f\n"%(kx[i],costRy[i], costRLTy[i], costERLTy[i], costSCMEy[i] ) )

f.close()


f = open('result_ftime.txt','w')

for i in range(len(kx)):
     f.write("%4d   %7.4f   %7.4f   %7.4f  %7.4f\n"%(kx[i],timeRy[i], timeRLTy[i], timeERLTy[i], timeSCMEy[i] ) )
     
f.close()

#*****************************************  data write to file


ls_v = '-'
lw_v = 1.5
ms_v = 10
md_v = 1



fig, ax = plt.subplots()
ax.plot(kx, costRy, color = 'r', marker = '^',ls=ls_v, lw = lw_v, label = 'R-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, costRLTy,color = 'b', marker = 'd',ls=ls_v, lw = lw_v, label = 'RLT-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, costERLTy,color = 'm', marker = '*',ls=ls_v, lw = lw_v, label = 'ERLT-RIM', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
ax.plot(kx, costSCMEy,color = 'g', marker = 'o',ls=ls_v, lw = lw_v, label = 'CmH', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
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
plt.ylim(0,11)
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
ax.plot(kx, timeSCMEy,color = 'g', marker = 'o',ls=ls_v, lw = lw_v, label = 'CmH', markerfacecolor="None", ms = ms_v, markeredgewidth=md_v)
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



f1.close()
f2.close()

frequency = 2200  # Set Frequency To 2500 Hertz
duration = 10  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)