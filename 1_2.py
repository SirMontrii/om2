
from scipy.optimize import linprog

# Objective function
# Negative values because linprog minimizes by default
c = [-4000, -2000, -5000]

# Resource constraints
A = [
    [12, 7, 9],
    [22, 18, 16],
    [2, 4, 3]
]

# Available resources
b = [1260, 19008, 396]

# Non-negative bounds
bounds = [(0, None), (0, None), (0, None)]

# Solve the LPP
result = linprog(
    c,
    A_ub=A,
    b_ub=b,
    bounds=bounds,
    method="highs"
)

if result.success:

    row_boat, canoe, kayak = result.x

    # Calculate resource utilization
    labor_used = 12*row_boat + 7*canoe + 9*kayak
    wood_used = 22*row_boat + 18*canoe + 16*kayak
    screws_used = 2*row_boat + 4*canoe + 3*kayak

    print("Optimal Production Plan")
    print("Row Boats:", round(row_boat))
    print("Canoes:", round(canoe))
    print("Kayaks:", round(kayak))

    print(f"Maximum Revenue: Rs. {-result.fun:,.2f}")

    print("\nResource Utilization")

    print("Labor Used:", labor_used)
    print("Unused Labor:", 1260-labor_used)

    print("Wood Used:", wood_used)
    print("Unused Wood:", 19008-wood_used)

    print("Screws Used:", screws_used)
    print("Unused Screws:", 396-screws_used)

else:
    print("No optimal solution found.")
    print(result.message)
