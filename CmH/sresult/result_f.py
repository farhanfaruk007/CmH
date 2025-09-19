import numpy as np
import networkx as nx
import time as tm
import random as rm

try:
    import matplotlib.pyplot as plt
except:
    raise


import winsound


kx = []
costRy = []
costRLTy = []
costSCMEy = []



timeRy = []
timeRLTy = []
timeSCMEy = []




ls_val = '-'
lw_val = 1.5
ms_val = 10
markeredgewidth_val = 1














#**********************************************************************************
###                                                     Facebook dataset
#**********************************************************************************

kx = []


costRy = []
costRLTy = []
costSCMEy = []



timeRy = []
timeRLTy = []
timeSCMEy = []


kx = np.arange(0,104,4)


#f1 = open('fcost.txt','r')
#f2 = open('ftime.txt','r')

i=0









f = open('fcost.txt','r')


i = 1    
for line in f:
    if i==1:
        kx = [x for x in line.split()] 
        
    
    if i==2:
        costRy = [x for x in line.split()]
        
    if i==3:
        costRLTy = [x for x in line.split()]
        
    if i==4:
        costSCMEy = [x for x in line.split()]
    i = i+1
    
    


print(kx)
print(costRy)
print(costRLTy)
print(costSCMEy)





frequency = 2500  # Set Frequency To 2500 Hertz
duration = 100  # Set Duration To 1000 ms == 1 second
winsound.Beep(frequency, duration)