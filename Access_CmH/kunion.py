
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



def small_union(sets, k):
    """
    Choose `k` elements from `sets` and return their union.  Attempt
    to return a fairly small union using a greedy approach.

    >>> small_union([{1,2}, {2,3}, {1,2,3}, {1}, {2}], 3)
    set([1, 2])
    >>> small_union([{1,2}, {2,3}, {3,4}, {1,4}], 3)
    set([1, 2, 3, 4])
    """
    union = set()
    for i in range(k):
        s = min(sets, key = lambda s: len(s | union))
        sets.remove(s)
        union |= s
    return union





sets = [{2, 10,50, 57,78}, {3, 15,18}, {4, 8,10,15,17,18}, {5,55,56,60,65,66,69}, {6,10,15,17,18}]

#sets = [{1,2}, {2,3}, {1,2,3}, {1}, {2}]#[{1,2}, {2,3}, {3,4}, {1,4}]
k = 3


p = small_union(sets, k)

print (p)