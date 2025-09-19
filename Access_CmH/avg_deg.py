# -*- coding: utf-8 -*-
"""
Created on Sat Jun  8 12:20:03 2019

@author: Ashis
"""

import matplotlib.pyplot as plt
import networkx as nx

g = nx.Graph()




#***************** MAIN *********************
k = 4

g = nx.DiGraph()



f = open('r500.txt', 'r')   #     3e     ep1k   

#f_call.txt N = 75,879      E = 508,837 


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



print (nx.info(g))






















