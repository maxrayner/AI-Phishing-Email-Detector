# Network part of project
import math

def sigmoid(x):
    return 1 / (1+math.exp(-x))

def ReLu(x):
    return max(0,x)


