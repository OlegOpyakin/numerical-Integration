import numpy as np
from typing import Callable, Tuple


def rectangle_method(f: Callable, a: float, b: float, n: int) -> float:
    """
    Compute integral using rectangle (midpoint) method with constant step.
    
    Formula: I ≈ h * Σf(x_{i+1/2}) where x_{i+1/2} = (x_i + x_{i+1})/2
    
    Args:
        f: Function to integrate
        a: Lower bound
        b: Upper bound
        n: Number of intervals
        
    Returns:
        Approximate integral value
    """
    h = (b - a) / n
    result = 0.0
    
    for i in range(n):
        x_mid = a + (i + 0.5) * h
        result += f(x_mid)
    
    return h * result


def trapezoid_method(f: Callable, a: float, b: float, n: int) -> float:
    """
    Compute integral using trapezoid method with constant step.
    
    Formula: I ≈ (h/2) * [f(a) + 2*Σf(x_i) + f(b)]
    
    Args:
        f: Function to integrate
        a: Lower bound
        b: Upper bound
        n: Number of intervals
        
    Returns:
        Approximate integral value
    """
    h = (b - a) / n
    result = f(a) + f(b)
    
    for i in range(1, n):
        x_i = a + i * h
        result += 2 * f(x_i)
    
    return h * result / 2


def simpson_method(f: Callable, a: float, b: float, n: int) -> float:
    """
    Compute integral using Simpson's method with constant step.
    
    Formula: I ≈ (h/6) * [f(x_0) + 4*f(x_{1/2}) + 2*f(x_1) + ... + f(x_N)]
    
    Args:
        f: Function to integrate
        a: Lower bound
        b: Upper bound
        n: Number of intervals
        
    Returns:
        Approximate integral value
    """
    h = (b - a) / n
    result = f(a) + f(b)
    
    # Add midpoints with coefficient 4
    for i in range(n):
        x_mid = a + (i + 0.5) * h
        result += 4 * f(x_mid)
    
    # Add interior points with coefficient 2
    for i in range(1, n):
        x_i = a + i * h
        result += 2 * f(x_i)
    
    return h * result / 6


def compute_theoretical_error_bound(f_derivative_max: float, h: float, 
                                   a: float, b: float, method: str) -> float:
    """
    Compute theoretical error bound for quadrature methods.
    
    Args:
        f_derivative_max: Maximum absolute value of relevant derivative
        h: Step size
        a: Lower bound
        b: Upper bound
        method: Method name ('rectangle', 'trapezoid', or 'simpson')
        
    Returns:
        Theoretical error bound
    """
    if method == 'rectangle':
        # Error: M_2 * h^2 * (b-a) / 24
        return f_derivative_max * h**2 * (b - a) / 24
    elif method == 'trapezoid':
        # Error: M_2 * h^2 * (b-a) / 12
        return f_derivative_max * h**2 * (b - a) / 12
    elif method == 'simpson':
        # Error: M_4 * h^4 * (b-a) / 2880
        return f_derivative_max * h**4 * (b - a) / 2880
    elif method == 'simpson_alt':
        # Error: M_4 * h^4 * (b-a) / 180
        return f_derivative_max * h**4 * (b - a) / 180
    else:
        raise ValueError(f"Unknown method: {method}")


def compute_required_step(epsilon: float, f_derivative_max: float,
                         a: float, b: float, method: str) -> float:
    """
    Compute required step size to achieve desired accuracy.
    
    Args:
        epsilon: Desired accuracy
        f_derivative_max: Maximum absolute value of relevant derivative
        a: Lower bound
        b: Upper bound
        method: Method name
        
    Returns:
        Required step size
    """
    if method == 'rectangle':
        # h = sqrt(24 * epsilon / (M_2 * (b-a)))
        return np.sqrt(24 * epsilon / (f_derivative_max * (b - a)))
    elif method == 'trapezoid':
        # h = sqrt(12 * epsilon / (M_2 * (b-a)))
        return np.sqrt(12 * epsilon / (f_derivative_max * (b - a)))
    elif method == 'simpson':
        # h = (2880 * epsilon / (M_4 * (b-a)))^(1/4)
        return (2880 * epsilon / (f_derivative_max * (b - a)))**(1/4)
    elif method == 'simpson_alt':
        # h = (180 * epsilon / (M_4 * (b-a)))^(1/4)
        return (180 * epsilon / (f_derivative_max * (b - a)))**(1/4)
    else:
        raise ValueError(f"Unknown method: {method}")
