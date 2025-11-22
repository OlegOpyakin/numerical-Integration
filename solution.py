import numpy as np
from quadrature import (
    rectangle_method, trapezoid_method, simpson_method,
    compute_theoretical_error_bound, compute_required_step
)
from test_functions import get_test_function, get_derivative_max


def solve_task_for_function(task_number, func_name, steps=[0.1, 0.02], epsilon=1e-4):
    """
    Solve all parts of the task for a given function.
    
    Args:
        task_number: Task number (1-3)
        func_name: Name for output
        steps: List of step sizes to test
        epsilon: Desired accuracy for step estimation
    """
    func, bounds, exact_value = get_test_function(task_number)
    m2_max = get_derivative_max(task_number, 2)
    m4_max = get_derivative_max(task_number, 4)
    
    a, b = bounds
    
    print(f"\n{'='*80}")
    print(f"Task: {func_name}")
    print(f"Bounds: [{a}, {b}], Exact value: {exact_value}")
    print(f"{'='*80}")
    
    methods = [
        ('rectangle', rectangle_method, m2_max, 2),
        ('trapezoid', trapezoid_method, m2_max, 2),
        ('simpson', simpson_method, m4_max, 4)
    ]
    
    for h in steps:
        n = int((b - a) / h)
        
        print(f"\n--- Step h = {h} (n = {n} intervals) ---")
        
        for method_name, method_func, m_max, order in methods:
            computed = method_func(func, a, b, n)
            actual_error = abs(computed - exact_value)
            theoretical_error = compute_theoretical_error_bound(m_max, h, a, b, method_name)
            
            print(f"\n{method_name.capitalize()} method:")
            print(f"  Computed value:      {computed:.10f}")
            print(f"  Actual error:        {actual_error:.2e}")
            print(f"  Theoretical bound:   {theoretical_error:.2e}")
            
            if theoretical_error > 0:
                ratio = actual_error / theoretical_error
                print(f"  Ratio (actual/theo): {ratio:.4f}")
    
    print(f"\n--- Step estimation for epsilon = {epsilon} ---")
    
    for method_name, method_func, m_max, order in methods:
        h_required = compute_required_step(epsilon, m_max, a, b, method_name)
        n_required = int(np.ceil((b - a) / h_required))
        h_actual = (b - a) / n_required
        
        print(f"\n{method_name.capitalize()} method:")
        print(f"  Theoretical h:       {h_required:.6f}")
        print(f"  Required n:          {n_required}")
        print(f"  Actual h:            {h_actual:.6f}")
        
        computed = method_func(func, a, b, n_required)
        actual_error = abs(computed - exact_value)
        print(f"  Computed value:      {computed:.10f}")
        print(f"  Actual error:        {actual_error:.2e}")
        print(f"  Satisfies epsilon:   {actual_error <= epsilon}")


def main():
    """Main function to solve all tasks."""
    
    print("Numerical Integration - Task Solutions")
    print("=" * 80)
    
    # Task 1.1-1.3: f(x) = x(10x + 1)(10x + 2)
    solve_task_for_function(
        task_number=1,
        func_name="f(x) = x(10x + 1)(10x + 2)",
        steps=[0.1, 0.02],
        epsilon=1e-4
    )
    
    # Task 1.4: f(x) = ln(x)
    solve_task_for_function(
        task_number=2,
        func_name="f(x) = ln(x)",
        steps=[0.1, 0.02],
        epsilon=1e-4
    )
    
    # Task 1.5: f(x) = e^(4x) * sin(40πx)
    solve_task_for_function(
        task_number=3,
        func_name="f(x) = e^(4x) * sin(40πx)",
        steps=[0.1, 0.02],
        epsilon=1e-4
    )
    
    print(f"\n{'='*80}")
    print("All tasks completed!")
    print(f"{'='*80}\n")


if __name__ == "__main__":
    main()
