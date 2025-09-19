# -*- coding: utf-8 -*-
"""
Created on Mon Aug 14 00:47:28 2017

@author: Ashis
"""
import numpy as np
import networkx as nx
import time as tm
import random as rm
import seaborn as sns
import scipy

#import nxviz as nv



from scipy.stats import norm
import scipy.stats as stats


import matplotlib.mlab as mlab
#from nxviz import CircosPlot
import math

try:
    import matplotlib.pyplot as plt
except:
    raise


"""
g = nx.erdos_renyi_graph(100,0.1)



N = g.order()
E = g.size()

G = g.to_directed()

"""


g = nx.DiGraph()



f = open('2t.txt', 'r+')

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



#steelblue

"""
plt.figure(figsize=(12, 12))
nx.draw_circular(G,edge_color='black', edge_size = 1, linewidths = 0, width = 0.05,  node_size=40, node_color='red')#, pos=nx.spring_layout(G), edge_color='lightgrey', node_size=40, node_color='red')
#plt.title('Graph Representation of Sleeping Giant Trail Map', size=15)


"""
#plt.title('Graph Representation of Sleeping Giant Trail Map', size=15)


print("N = ",N)

print("Started Drawing...")

start_timeR = tm.time()

plt.figure(figsize=(8, 8))


pos = nx.spring_layout(g, iterations=81306)
nx.draw(g, pos, node_color=range(81306), node_size=700, edge_size = 0.6,linewidths = 0.2, width = 0.02,cmap=plt.cm.Reds)
plt.savefig('tw.jpg', format='jpg', dpi=100)

#plt.show()







"""
plt.figure()
nx.draw(g, pos=nx.spring_layout(g), edge_color='black', edge_size = 1, linewidths = 0, width = 0.015,  node_size=7, node_color='r')
#nx.draw_circular(G,edge_color='steelblue', edge_size = 1, linewidths = 0, width = 0.05,  node_size=40, node_color='red')#, pos=nx.spring_layout(G), edge_color='lightgrey', node_size=40, node_color='red')
#plt.title('Graph Representation of Sleeping Giant Trail Map', size=15)

#nx.draw(G,edge_color='r', edge_size = 1, linewidths = 0, width = 0.051,  node_size=140, node_color='blue')
"""

plt.show()

end_timeR = tm.time()

time = (end_timeR - start_timeR)

print("%5.2f", time, "Sec")









print (N, E)

#nx.draw(g)

#nx.draw(G)


#c = nv.CircosPlot(G)

#c.draw()

#nx.draw(G,pos=nx.spring_layout(G))
#, pos=nx.spring_layout(G), edge_color='lightgrey', node_size=40, node_color='red')

"""
plt.figure(figsize=(16, 12))

start_timeR = tm.time()
 
nx.draw(G,edge_color='r', edge_size = 1, linewidths = 0, width = 0.051,  node_size=140, node_color='blue')


plt.savefig('erdos.eps', format='eps', dpi=3600)
plt.show()

end_timeR = tm.time()

time = (end_timeR - start_timeR)
print("%5.2f", time, "Sec")

"""