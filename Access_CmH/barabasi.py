

import networkx as nx
import matplotlib.pyplot as plt

n=500 #Number of nodes
m=10 #Number of initial links
seed=100
g=nx.barabasi_albert_graph(n, m, seed)
#nx.draw(G)
#plt.show()

N = g.order()
E = g.size()


print (N, E)