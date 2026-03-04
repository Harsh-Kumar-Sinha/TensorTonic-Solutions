def gradient_descent_quadratic(a, b, c, x0, lr, steps):
    """
    Return final x after 'steps' iterations.
    """
    # Write code here
    x_old = x_new = x0
    for i in range(steps):
        derivative = 2*a*x_old + b
        x_new = x_old - lr*derivative
        x_old = x_new
        
    return x_new