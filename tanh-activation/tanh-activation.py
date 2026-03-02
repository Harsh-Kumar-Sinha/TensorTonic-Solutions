import numpy as np

def tanh(x):
    """
    Implement Tanh activation function.
    """
    # Write code here
    arr = np.array(x)
    a,b = np.exp(arr),np.exp(-arr)
    return (a-b)/(a+b)    