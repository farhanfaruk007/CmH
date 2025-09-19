import numpy as np
import networkx as nx
import time as tm
import random as rm

try:
    import matplotlib.pyplot as plt
except:
    raise



def hop_by_hop(g,S):
    gamma1 = gamma = set()
    
    for v in S:                 # for every target node
        th = rm.uniform(0.4,0.9)
        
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

k = 4

g = nx.DiGraph()



f = open('fb1k.txt', 'r+')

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




MC = 10
kx = np.arange(0,52,5)
costRy = np.zeros(len(kx))
costRLTy = np.zeros(len(kx))

activey= np.zeros(len(kx))

timeRy = np.zeros(len(kx))
timeRLTy = np.zeros(len(kx))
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
   
    costRy[kx_size] = cost / (MC*1000)
    timeRy[kx_size] = time / MC 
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
   
    costRLTy[kx_size] = cost / (MC*1000)
    timeRLTy[kx_size] = time / MC 
    kx_size += 1         
    
    

     

print ("N = ", N)
print ("E = ", E)
    
#***********************************************************   1
#fig, ax = plt.subplots()

plt.plot(kx,costRy, color = 'r', marker = '2',ls='--', lw = 3.0, label = 'R-RIM')
plt.plot(kx,costRLTy, color = 'b', marker = '1',ls='--', lw = 3.0, label = 'RLT-RIM')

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