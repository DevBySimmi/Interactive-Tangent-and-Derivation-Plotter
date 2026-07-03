import numpy as np
import matplotlib.pyplot as plt

# Function
def expr(x):
    return x**3

# Derivative
def expr_der(x):
    return 3*x**2

# Values
values = np.linspace(-10, 10, 500)

# Point of tangency
x1 = -5
y1 = expr(x1)
slope = expr_der(x1)

# Tangent line
def tangent(x):
    return slope*(x-x1) + y1

# Normal line
normal_slope = -1/slope
def normal(x):
    return normal_slope*(x-x1) + y1

# Create figure
plt.figure(figsize=(12,8))

# Original function
plt.plot(values,
         expr(values),
         linewidth=3,
         label='f(x) = x³')

# Derivative curve
plt.plot(values,
         expr_der(values),
         '--',
         linewidth=2,
         label="f'(x) = 3x²")

# Tangent line
xrange = np.linspace(x1-5, x1+5, 100)
plt.plot(xrange,
         tangent(xrange),
         '--',
         linewidth=3,
         label=f'Tangent at x={x1}')

# Normal line
plt.plot(xrange,
         normal(xrange),
         ':',
         linewidth=2,
         label='Normal line')

# Point of tangency
plt.scatter(x1,
            y1,
            s=200,
            color='red',
            zorder=5,
            label=f'({x1},{y1})')

# Vertical helper line
plt.axvline(x=x1,
            linestyle='--',
            alpha=0.5)

# Shade area under curve
x_fill = np.linspace(-2,2,100)
plt.fill_between(x_fill,
                 expr(x_fill),
                 alpha=0.2)

# Coordinate annotation
plt.annotate(f'({x1},{y1})',
             xy=(x1,y1),
             xytext=(-7,100),
             arrowprops=dict(arrowstyle='->'),
             fontsize=12)

# Tangent equation
equation = f"y = {slope}x + {int(y1 - slope*x1)}"
plt.text(2,
         700,
         equation,
         bbox=dict(boxstyle='round'))

# Slope box
plt.text(-9,
         -500,
         f"Slope = {slope}",
         bbox=dict(boxstyle='round'))

# Axes
plt.axhline(0,
            color='black',
            linewidth=1)
plt.axvline(0,
            color='black',
            linewidth=1)

# Labels
plt.title('Function, Derivative, Tangent and Normal Line',
          fontsize=18)
plt.xlabel('x', fontsize=14)
plt.ylabel('y', fontsize=14)

plt.grid(True, alpha=0.3)
plt.legend(fontsize=11)

plt.show()

# Print information
print("Function: f(x)=x³")
print("Derivative: f'(x)=3x²")
print(f"Point of tangency: ({x1},{y1})")
print(f"Slope: {slope}")
print(f"Tangent equation: y={slope}x+{int(y1-slope*x1)}")
print(f"Normal slope: {normal_slope:.5f}")