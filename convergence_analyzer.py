import numpy as np
import matplotlib.pyplot as plt
from quadrature import rectangle_method, trapezoid_method, simpson_method
from test_functions import get_test_function
from scipy import integrate

def find_first_satisfying_n(f, a, b, method, n_values, true_value, epsilon):
    """
    Find the first n where the error is within epsilon tolerance.
    
    Args:
        f: Function to integrate
        a, b: Integration bounds
        method: Integration method
        n_values: Array of n values to test
        true_value: True integral value
        epsilon: Error tolerance
        
    Returns:
        First n satisfying the condition, or None if not found
    """
    for n in n_values:
        computed = method(f, a, b, n)
        error = abs(computed - true_value)
        if error <= epsilon:
            return n
    return None


def plot_convergence(f, a, b, 
                     true_value, func_name, epsilon=None,
                     n_values=None, save_path=None):
    """
    Plot convergence with epsilon tolerance bands showing where methods satisfy error threshold.
    
    Args:
        f: Function to integrate
        a, b: Integration bounds
        true_value: True integral value
        func_name: Name of function for plot title
        n_values: Array of intervals to test
        save_path: Path to save the plot
    """
    if n_values is None:
        n_values = np.array([2, 3, 4, 5, 6, 8, 12, 16, 24, 32, 64, 128, 256, 512, 1024, 2048])
    
    if epsilon is None:
        epsilon = abs(true_value) * 0.001
    
    rectangle_values = []
    trapezoid_values = []
    simpson_values = []
    
    for n in n_values:
        rectangle_values.append(rectangle_method(f, a, b, n))
        trapezoid_values.append(trapezoid_method(f, a, b, n))
        simpson_values.append(simpson_method(f, a, b, n))
    
    rectangle_n = find_first_satisfying_n(f, a, b, rectangle_method, n_values, true_value, epsilon)
    trapezoid_n = find_first_satisfying_n(f, a, b, trapezoid_method, n_values, true_value, epsilon)
    simpson_n = find_first_satisfying_n(f, a, b, simpson_method, n_values, true_value, epsilon)
    
    fig, ax = plt.subplots(figsize=(14, 9))
    
    ax.axhspan(true_value - epsilon, true_value + epsilon, 
               alpha=0.2, color='yellow', 
               label=f'ε tolerance', zorder=0)
    
    # Plot each method
    ax.plot(n_values, rectangle_values, 'o-', label='Rectangle Method', 
            linewidth=2.5, markersize=8, color='blue', zorder=3)
    ax.plot(n_values, trapezoid_values, 's-', label='Trapezoid Method', 
            linewidth=2.5, markersize=8, color='green', zorder=3)
    ax.plot(n_values, simpson_values, '^-', label='Simpson Method', 
            linewidth=2.5, markersize=8, color='red', zorder=3)
    
    # Plot true value as horizontal line
    ax.axhline(y=true_value, color='black', linestyle='--', 
               linewidth=2.5, label=f'True Value = {true_value:.6f}', zorder=2)
    
    # Mark first satisfying n for each method with vertical lines
    colors = {'Rectangle': 'blue', 'Trapezoid': 'green', 'Simpson': 'red'}
    ns = {'Rectangle': rectangle_n, 'Trapezoid': trapezoid_n, 'Simpson': simpson_n}
    
    for method_name, n_first in ns.items():
        if n_first is not None:
            ax.axvline(x=n_first, color=colors[method_name], linestyle=':', 
                      linewidth=2, alpha=0.7, zorder=1)
            ax.plot(n_first, true_value, 'o', color=colors[method_name], 
                   markersize=12, markeredgewidth=2, markerfacecolor='white',
                   zorder=4)
    
    ax.set_xlabel('Number of Intervals (n)', fontsize=14, fontweight='bold')
    ax.set_ylabel('Integral Value', fontsize=14, fontweight='bold')
    ax.set_title(f'Convergence Analysis: {func_name}', 
                 fontsize=16, fontweight='bold', pad=20)
    ax.legend(fontsize=11, loc='best')
    ax.grid(True, which='both', alpha=0.3)
    ax.set_xscale('log')
    
    ax.minorticks_on()
    ax.grid(which='minor', linewidth=0.25, alpha=0.2)
    
    plt.tight_layout()
    
    if save_path:
        plt.savefig(save_path, dpi=150, bbox_inches='tight')
        print(f"Plot saved to: {save_path}")
    
    # Print summary
    print(f"\n{func_name}")
    print("=" * 70)
    print(f"True integral value: {true_value:.10f}")
    print(f"Epsilon threshold (0.1%): {epsilon:.2e}")
    print(f"\nFirst n satisfying ε tolerance:")
    for method_name, n_first in ns.items():
        if n_first is not None:
            print(f"  {method_name:12s}: n = {n_first:4d}")
        else:
            print(f"  {method_name:12s}: n > {n_values[-1]} (not satisfied)")
    
    print(f"\nFinal values at n={n_values[-1]}:")
    print(f"  Rectangle: {rectangle_values[-1]:.10f}, Error: {abs(rectangle_values[-1] - true_value):.2e}")
    print(f"  Trapezoid: {trapezoid_values[-1]:.10f}, Error: {abs(trapezoid_values[-1] - true_value):.2e}")
    print(f"  Simpson:   {simpson_values[-1]:.10f}, Error: {abs(simpson_values[-1] - true_value):.2e}")
    print()
    
    plt.close()


def main():
    print("Generate convergence plots for multiple test functions")
    
    # Test 1: Polynomial function
    func_1_info = get_test_function(1)
    plot_convergence(
        func_1_info[0], func_1_info[1][0], func_1_info[1][1], func_1_info[2],
        epsilon=abs(func_1_info[2]) * 0.01,
        func_name=r'$f(x) = e^{-x} \sin(2\pi x)$ on $[0, 2]$',
        save_path='graphs/enhanced_convergence_task1.png'
    )

    # Test 2: ln function, which is very big around zero
    func_2_info = get_test_function(2)
    plot_convergence(
        func_2_info[0], func_2_info[1][0], func_2_info[1][1], func_2_info[2],
        epsilon=abs(func_2_info[2]) * 0.01,
        func_name=r'$f(x) = ln(x)$ on $[0, 1]$',
        save_path='graphs/enhanced_convergence_task2.png'
    )

    # Test 3: Highly oscillatory function
    func_3_info = get_test_function(3)
    plot_convergence(
        func_3_info[0], func_3_info[1][0], func_3_info[1][1], func_3_info[2],
        epsilon=abs(func_3_info[2]),
        func_name=r'$f(x) = e^{4x} \sin(40\pi x)$ on $[0, 1]$',
        save_path='graphs/enhanced_convergence_task3.png'
    )
    
     # Test 4: non smooth function  around zero
    func_4_info = get_test_function(4)
    plot_convergence(
        func_4_info[0], func_4_info[1][0], func_4_info[1][1], func_4_info[2],
        epsilon=abs(func_4_info[2]) * 0.01,
        func_name=r'$f(x) = |x|$ on $[0, 1]$',
        save_path='graphs/enhanced_convergence_task4.png'
    )

if __name__ == "__main__":
    main()
