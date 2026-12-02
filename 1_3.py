
import numpy as np
from scipy.optimize import linprog

# Returns for five investment types over four years
returns = np.array([
    [0.80, 0.90, 0.60, 0.75, 1.00],
    [0.55, 0.65, 0.40, 0.60, 0.50],
    [0.30, 0.25, 0.30, 0.50, 0.20],
    [0.15, 0.12, 0.25, 0.35, 0.10]
])

# Available capital for each year
available = np.array([500, 600, 750, 800])

# Maximum investment in each category
maximum = np.array([750, 600, 500, 800, 1000])

# Convert maximization into minimization
c = -returns.flatten()

# Yearly capital equality constraints
A_eq = np.zeros((4, 20))

for i in range(4):
    A_eq[i, i*5:(i+1)*5] = 1

# Investment category upper-bound constraints
A_ub = np.zeros((5, 20))

for j in range(5):
    for i in range(4):
        A_ub[j, i*5+j] = 1

# Solve the optimization problem
result = linprog(
    c,
    A_ub=A_ub,
    b_ub=maximum,
    A_eq=A_eq,
    b_eq=available,
    bounds=(0, None),
    method="highs"
)

if result.success:

    allocation = result.x.reshape(4, 5)

    print("\nOptimal Investment Allocation (Rs. in 000s)")

    print("Year       A       B       C       D       E")

    for i, row in enumerate(allocation):
        print(
            f"Year {i+1}:",
            *(f"{value:.0f}" for value in row)
        )

    print("\nTotal Investment by Type:")

    print(allocation.sum(axis=0))

    print(
        f"\nMaximum Net Return: "
        f"Rs. {-result.fun*1000:,.0f}"
    )

    print(
        f"Total Capital Invested: "
        f"Rs. {available.sum()*1000:,.0f}"
    )

    print(
        f"Final Amount Including Principal: "
        f"Rs. {(available.sum()-result.fun)*1000:,.0f}"
    )

else:
    print("No optimal solution found.")
    print(result.message)
