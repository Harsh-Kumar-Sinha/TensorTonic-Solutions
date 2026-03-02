def linear_layer_forward(X, W, b):
    import numpy as np
    """
    Compute the forward pass of a linear (fully connected) layer.
    """
    # Write code here
    return (np.dot(X,W) + b).tolist()