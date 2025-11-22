import numpy as np
from typing import Callable, Tuple


# Task 1:
def task1_function(x: float) -> float:
    """f(x) = x(10x + 1)(10x + 2)"""
    return x * (10 * x + 1) * (10 * x + 2)

TASK1_EXACT = 36.0
TASK1_BOUNDS = (0.0, 1.0)

def task1_second_derivative_max():
    return 660.0

def task1_fourth_derivative_max():
    return 1e-10


# Task 2: 
def task2_function(x: float) -> float:
    """f(x) = ln(x)"""
    if x <= 0:
        return -float('inf')
    return np.log(x)

TASK2_EXACT = -1.0 
TASK2_BOUNDS = (0.0, 1.0)

def task2_second_derivative_max():
    delta = 0.001
    return 1.0 / delta**2

def task2_fourth_derivative_max():
    delta = 0.001
    return 6.0 / delta**4


# Task 3: 
def task3_function(x: float) -> float:
    """f(x) = e^(4x) * sin(40πx)"""
    return np.exp(4 * x) * np.sin(40 * np.pi * x)

TASK3_EXACT = -0.426089
TASK3_BOUNDS = (0.0, 1.0)

def task3_second_derivative_max():
    return 1e6

def task3_fourth_derivative_max():
    return 1e10


# Task 4:
def task4_function(x: float) -> float:
    """f(x) = |x|"""
    return abs(x)

TASK4_EXACT = 2.5
TASK4_BOUNDS = (-1.0, 2.0)

def task4_second_derivative_max():
    return 1e-10


# Task 5: 
def task5_function(x: float) -> float:
    """f(x) = ln(x) / (1 + x^(3/2))"""
    if x <= 0:
        return -float('inf')
    return np.log(x) / (1 + x**(3/2))

TASK5_EXACT = None
TASK5_BOUNDS = (0.0, 1.0)

def task5_split_integral(delta: float = 0.1) -> Tuple[float, float]:
    """
    Split the integral at x=delta for special handling.
    
    Returns:
        Tuple of (delta_value, bounds_for_I2)
    """
    return delta, (delta, 1.0)


# Helper function to get test function info
def get_test_function(task_number: int) -> Tuple[Callable, Tuple[float, float], float]:
    """
    Get test function, bounds, and exact value for a given task.
    
    Args:
        task_number: Task number (1-5)
        
    Returns:
        Tuple of (function, (a, b), exact_value)
    """
    if task_number == 1:
        return task1_function, TASK1_BOUNDS, TASK1_EXACT
    elif task_number == 2:
        return task2_function, TASK2_BOUNDS, TASK2_EXACT
    elif task_number == 3:
        return task3_function, TASK3_BOUNDS, TASK3_EXACT
    elif task_number == 4:
        return task4_function, TASK4_BOUNDS, TASK4_EXACT
    elif task_number == 5:
        return task5_function, TASK5_BOUNDS, TASK5_EXACT
    else:
        raise ValueError(f"Invalid task number: {task_number}")


def get_derivative_max(task_number: int, derivative_order: int) -> float:
    """
    Get maximum absolute value of derivative for error estimation.
    
    Args:
        task_number: Task number (1-5)
        derivative_order: 2 or 4
        
    Returns:
        Maximum absolute value of the specified derivative
    """
    if derivative_order == 2:
        if task_number == 1:
            return task1_second_derivative_max()
        elif task_number == 2:
            return task2_second_derivative_max()
        elif task_number == 3:
            return task3_second_derivative_max()
        elif task_number == 4:
            return task4_second_derivative_max()
    elif derivative_order == 4:
        if task_number == 1:
            return task1_fourth_derivative_max()
        elif task_number == 2:
            return task2_fourth_derivative_max()
        elif task_number == 3:
            return task3_fourth_derivative_max()
    
    raise ValueError(f"No derivative info for task {task_number}, order {derivative_order}")
