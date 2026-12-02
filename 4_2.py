
import numpy as np
from itertools import combinations

# Original maximization objective
def objective(x):
    x1, x2 = x

    return (
        4*x1 + 6*x2
        - 2*x1**2
        - 2*x1*x2
        - 2*x2**2
    )


# Hessian matrix
H = np.array([
    [4.0, 2.0],
    [2.0, 4.0]
])

# Objective coefficient vector
c = np.array([4.0, 6.0])


# Constraints: A*x <= b
A = np.array([
    [1.0, 2.0],
    [-1.0, 0.0],
    [0.0, -1.0]
])

b = np.array([2.0, 0.0, 0.0])

constraint_names = [
    "x1 + 2*x2 = 2",
    "x1 = 0",
    "x2 = 0"
]

tolerance = 1e-8

candidates = []


# Enumerate active sets
for number_active in range(len(b) + 1):

    for active_set in combinations(
        range(len(b)), number_active
    ):

        if active_set:
            A_active = A[list(active_set)]
            b_active = b[list(active_set)]

        else:
            A_active = np.empty((0, 2))
            b_active = np.empty(0)

        # Construct KKT matrix
        kkt_matrix = np.block([
            [H, A_active.T],
            [A_active, np.zeros(
                (number_active, number_active)
            )]
        ])

        rhs = np.concatenate([c, b_active])

        try:
            solution = np.linalg.solve(
                kkt_matrix, rhs
            )

        except np.linalg.LinAlgError:
            continue

        if not np.allclose(
            kkt_matrix @ solution,
            rhs,
            atol=tolerance
        ):
            continue

        x = solution[:2]
        multipliers = solution[2:]

        # Check primal feasibility
        feasible = np.all(
            A @ x <= b + tolerance
        )

        # Check dual feasibility
        dual_feasible = np.all(
            multipliers >= -tolerance
        )

        if feasible and dual_feasible:
            candidates.append(
                (objective(x), x, active_set, multipliers)
            )


# Select the best feasible solution
if not candidates:
    raise RuntimeError("No feasible KKT solution found.")

maximum_z, optimal_x, active_set, multipliers = max(
    candidates,
    key=lambda item: item[0]
)


# Display results
print("QUADRATIC PROGRAMMING - KKT SOLUTION")

print(f"Optimal x1: {optimal_x[0]:.6f}")
print(f"Optimal x2: {optimal_x[1]:.6f}")

print(f"Maximum value of Z: {maximum_z:.6f}")

print("\nACTIVE CONSTRAINTS AND MULTIPLIERS")

if active_set:

    for index, multiplier in zip(
        active_set, multipliers
    ):
        print(
            f"{constraint_names[index]} | "
            f"Multiplier = {multiplier:.6f}"
        )

else:
    print("No inequality constraint is active.")


# Feasibility check
print("\nFEASIBILITY CHECK")

print(
    f"x1 + 2*x2 = "
    f"{optimal_x[0] + 2*optimal_x[1]:.6f}"
)

print("x1 >= 0:", optimal_x[0] >= -tolerance)
print("x2 >= 0:", optimal_x[1] >= -tolerance)


# Stationarity check
stationarity = (
    H @ optimal_x - c
    + A[list(active_set)].T @ multipliers
)

print(
    "Stationarity residual:",
    np.linalg.norm(stationarity)
)

print(
    "KKT solution verified:",
    np.linalg.norm(stationarity) <= 1e-7
)
