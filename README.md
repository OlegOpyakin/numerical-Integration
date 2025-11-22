# Numerical Integration Methods

This project implements and analyzes classical numerical integration methods (quadrature formulas) for computing definite integrals, with focus on error analysis and convergence behavior.

## Project Structure

```t
numerical-Integration/
├── quadrature.py            # Core integration methods (rectangle, trapezoid, Simpson)
├── test_functions.py        # Test functions with exact values and derivatives
├── solution.py.             # Main solution script
├── convergence_analyzer.py  # Convergence analysis and visualization
├── graphs/                  # Generated convergence plots
├── LICENSE                  # MIT license
└── README.md                # This file
```

## Features

- **Three Quadrature Methods**: Rectangle (midpoint), Trapezoid, and Simpson's rule
- **Error Analysis**: Compare actual errors with theoretical bounds
- **Step Estimation**: Calculate required step size for desired accuracy
- **Test Functions**: Multiple functions including polynomial, logarithmic, and oscillatory
- **Convergence Visualization**: Plot convergence behavior with epsilon tolerance bands

## Usage

### Solve Task Problems

Compute integrals with fixed steps (h=0.1, h=0.02) and analyze errors:

```bash
python3 solution.py
```

This will:

- Compute integrals using all three methods
- Compare actual errors with theoretical bounds
- Estimate required step size for ε=10⁻⁴
- Analyze three different functions

### Generate Convergence Plots

Create convergence analysis graphs:

```bash
python3 convergence_analyzer.py
```

This generates plots showing how each method converges to the exact value with increasing number of intervals.

## Mathematical Methods

### Rectangle Method (Midpoint Rule)

```t
I ≈ h · Σf(x_{i+1/2})
```

Error: O(h²)

### Trapezoid Method

```t
I ≈ (h/2) · [f(a) + 2·Σf(x_i) + f(b)]
```

Error: O(h²)

### Simpson's Method

```t
I ≈ (h/6) · [f(x_0) + 4·f(x_{1/2}) + 2·f(x_1) + ... + f(x_n)]
```

Error: O(h⁴)

## Generated Plots

All plots are saved in the `graphs/` directory:

### Convergence Analysis

- `enhanced_convergence_task1.png` - Polynomial function convergence
![enhanced_convergence_task1.png](graphs/enhanced_convergence_task1.png)

- `enhanced_convergence_task2.png` - Logarithmic function convergence
![enhanced_convergence_task2.png](graphs/enhanced_convergence_task2.png)

- `enhanced_convergence_task3.png` - Oscillatory function convergence
![enhanced_convergence_task3.png](graphs/enhanced_convergence_task3.png)

- `enhanced_convergence_task4.png` - Absolute value function convergence
![enhanced_convergence_task4.png](graphs/enhanced_convergence_task4.png)

Each plot shows:

- Three methods' computed values vs number of intervals
- True value as horizontal line
- Epsilon tolerance band (yellow region)
- First n satisfying tolerance (marked with circles)
