import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import fsolve

def equations(vars, x1, y1, R, A, B):
    """
    Defines the system of equations.
    Circle: (x - x1)^2 + (y - y1)^2 - R^2 = 0
    Parabola: y - A*x^2 - B = 0
    """
    x, y = vars
    eq1 = (x - x1)**2 + (y - y1)**2 - R**2
    eq2 = y - A * x**2 - B
    return [eq1, eq2]

def find_intersections(x1, y1, R, A, B):
    """
    Uses fsolve with multiple initial guesses to find all unique intersection points.
    """
    roots = []
    # Test a grid of guesses from -10 to 10 to ensure we catch all points
    guesses = [(x, y) for x in np.linspace(-10, 10, 5) for y in np.linspace(-10, 10, 5)]
    
    for guess in guesses:
        root = fsolve(equations, guess, args=(x1, y1, R, A, B))
        # Round heavily to avoid treating floating point inaccuracies as distinct roots
        root_rounded = (round(root[0], 5), round(root[1], 5))
        
        # Verify the root actually solves the equations (fsolve might just stop at a local min)
        eq_vals = equations(root, x1, y1, R, A, B)
        if np.isclose(eq_vals[0], 0, atol=1e-4) and np.isclose(eq_vals[1], 0, atol=1e-4):
            if root_rounded not in roots:
                roots.append(root_rounded)
                
    return roots

def main():
    # Target Test Case defaults
    x1, y1 = 1.0, 0.0
    R = 4.0 # Sqrt of 16
    A = 0.5 # Parabola width multiplier
    B = 1.0 # Parabola offset

    print("--- Circle & Parabola Intersector ---")
    st_x1 = input(f"Enter circle center X (x1) [{x1}]: ").strip()
    x1 = float(st_x1) if st_x1 else x1
    
    st_y1 = input(f"Enter circle center Y (y1) [{y1}]: ").strip()
    y1 = float(st_y1) if st_y1 else y1
    
    st_R = input(f"Enter circle radius (R) [{R}]: ").strip()
    R = float(st_R) if st_R else R
    
    st_A = input(f"Enter parabola width (A for y=Ax^2+B) [{A}]: ").strip()
    A = float(st_A) if st_A else A
    
    st_B = input(f"Enter parabola offset (B for y=Ax^2+B) [{B}]: ").strip()
    B = float(st_B) if st_B else B

    # Find the intersections
    intersections = find_intersections(x1, y1, R, A, B)
    
    print("\nIntersection Points Found:")
    if len(intersections) == 0:
        print("None")
    else:
        for i, pt in enumerate(intersections):
            print(f"Point {i+1}: x = {pt[0]:.4f}, y = {pt[1]:.4f}")

    # Set up the plot from -10 to 10
    x_vals = np.linspace(-10, 10, 400)
    
    # Parabola data
    y_parabola = A * x_vals**2 + B
    
    # Circle data (using parametric equations for smooth rendering)
    theta = np.linspace(0, 2*np.pi, 400)
    x_circle = x1 + R * np.cos(theta)
    y_circle = y1 + R * np.sin(theta)

    plt.figure(figsize=(8, 8))
    plt.plot(x_vals, y_parabola, label=f'Parabola: y = {A}x² + {B}', color='blue')
    plt.plot(x_circle, y_circle, label=f'Circle: (x-{x1})² + (y-{y1})² = {R**2}', color='red')
    
    # Plot intersection points
    for pt in intersections:
        plt.plot(pt[0], pt[1], 'ko', markersize=6) # 'ko' means black circle
        
    plt.xlim(-10, 10)
    plt.ylim(-10, 10)
    plt.axhline(0, color='black',linewidth=1)
    plt.axvline(0, color='black',linewidth=1)
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    plt.title('Intersection of a Circle and a Parabola')
    plt.xlabel('X-axis')
    plt.ylabel('Y-axis')
    
    plt.show()

if __name__ == '__main__':
    main()