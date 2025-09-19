# -*- coding: utf-8 -*-
"""
Created on Mon Aug 14 00:47:28 2017

@author: Ashis
"""
import numpy as np
import networkx as nx
#import time as tm
import random as rm
import seaborn as sns
import scipy

from scipy.stats import norm
import scipy.stats as stats


import matplotlib.mlab as mlab
#from nxviz import CircosPlot
import math

try:
    import matplotlib.pyplot as plt
except:
    raise



g = nx.erdos_renyi_graph(200,0.1)

N = g.order()
E = g.size()


print (N, E)

#nx.draw(G2)