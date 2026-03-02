import numpy as np
from scipy.spatial.distance import cityblock

def manhattan_manual(x, y):
    return sum(abs(a - b) for a, b in zip(x, y))

def manhattan_cityblock(x, y):
    return cityblock(x, y)