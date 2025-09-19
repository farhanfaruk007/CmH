import numpy as np
import networkx as nx
import time as tm
import random as rm


import math
try:
    import matplotlib.pyplot as plt
except:
    raise



import winsound

#import seaborn as sns



f1 = open('1f.txt','r')

f2 = open('r500.txt','w')

count = 0

for line in f1:
    spl = line.strip().split()

    if len(spl) == 2:
        
        p1,q1 = spl  
        
     
        
        p = int(p1)
        q = int(q1) 
        
        print(p,q)

        if p <500 and q <500:
            f2.write("%d %d\n"%(p,q) )
            count+=1
            print("Edges: ", count)
        
print("Final Edges: ", count)

f1.close()
f2.close()



frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)
