# Operations Research: Theory & Viva Question Bank (Q&A)

---

### Ques 1: What is Simplex? Write the steps used in the simplex method.

**Answer:**
**What is Simplex?**
The **Simplex Method** is a step-by-step mathematical technique used to solve Linear Programming Problems (L.P.P.) with two or more variables. It starts at a basic feasible solution (usually the origin) and moves from one corner point (vertex) of the feasible region to an adjacent corner point, improving the objective function (maximizing profit or minimizing cost) at every step until the best (optimal) solution is found.

**Steps used in the Simplex Method:**
1. **Formulate the L.P.P.:** Write the objective function and all constraints clearly. Ensure the right-hand side (RHS) of all constraints is non-negative.
2. **Convert to Standard Form:** Convert inequalities ($\le, \ge$) into equations ($=$) by adding **slack variables** (for $\le$) or subtracting **surplus variables** and adding **artificial variables** (for $\ge$).
3. **Set up the Initial Simplex Table:** Put the coefficients of all variables into a table and find the initial basic feasible solution.
4. **Calculate $Z_j$ and $C_j - Z_j$ (Net Evaluation Row):**
   - For a maximization problem, if all $C_j - Z_j \le 0$, the current solution is **optimal**. Stop here.
   - Otherwise, continue to the next step.
5. **Find the Entering Variable (Key Column):** Pick the column with the largest positive $C_j - Z_j$ value.
6. **Find the Leaving Variable (Key Row):** Divide the RHS values by the positive values in the key column (Minimum Ratio Test). The row with the smallest non-negative ratio is the key row.
7. **Find the Pivot (Key) Element:** The number at the intersection of the key row and key column is the pivot element.
8. **Update the Table:** Divide the key row by the pivot element to make it $1$, and use row operations to make all other entries in the key column $0$.
9. **Repeat:** Repeat steps 4 to 8 until all values in the $C_j - Z_j$ row are $\le 0$.

---

### Ques 2: Describe a computational procedure of the simplex method for the solution of a maximization L.P.P.

**Answer:**
To solve a maximization L.P.P. (e.g., Maximize $Z = c_1x_1 + c_2x_2 + \dots + c_nx_n$ subject to $\le$ constraints):

1. **Standardization:** Add non-negative slack variables ($s_1, s_2, \dots$) to each $\le$ constraint to turn them into equalities. Give these slack variables a cost/profit coefficient of $0$ in the objective function.
2. **Initial Table:** List the slack variables as the initial Basic Variables ($B$). Their values equal the RHS ($X_B$).
3. **Compute Net Evaluations:** Calculate $Z_j = \sum C_B \cdot a_{ij}$ for each column, and then find $\Delta_j = C_j - Z_j$.
4. **Test for Optimality:**
   - If all $\Delta_j \le 0$, the current solution is optimal. Read the values of the basic variables from the $X_B$ column and calculate maximum $Z$.
   - If any $\Delta_j > 0$, the solution can be improved.
5. **Select Incoming Vector:** Choose the variable with the most positive $\Delta_j$ to enter the basis (Key Column).
6. **Select Outgoing Vector:** Compute the replacement ratio $\theta = \frac{X_B}{a_{ik}}$ for all $a_{ik} > 0$. The variable with the minimum non-negative ratio leaves the basis (Key Row).
7. **Pivot Operations:**
   - New Key Row $= \frac{\text{Old Key Row}}{\text{Pivot Element}}$
   - New Other Row $= \text{Old Row} - (\text{Key Column Entry} \times \text{New Key Row})$
8. **Iterate:** Repeat steps 3–7 until all $\Delta_j \le 0$.

---

### Ques 3: Explain the Transportation Problem (T.P.) and show that it can be considered as a Linear Programming Problem (L.P.P.).

**Answer:**
**Transportation Problem (T.P.):**
A Transportation Problem is a special type of optimization problem where the goal is to transport a single type of product from several **sources** (like factories) to several **destinations** (like warehouses or shops) at the **lowest possible total transportation cost**, while meeting supply limits and demand requirements.

**Why it is an L.P.P.:**
Let there be $m$ sources with supplies $a_1, a_2, \dots, a_m$ and $n$ destinations with demands $b_1, b_2, \dots, b_n$. Let $c_{ij}$ be the cost of transporting one unit from source $i$ to destination $j$, and $x_{ij}$ be the number of units transported.

- **Objective Function (Linear):**
  $$\text{Minimize } Z = \sum_{i=1}^{m} \sum_{j=1}^{n} c_{ij} x_{ij}$$
- **Supply Constraints (Linear):**
  $$\sum_{j=1}^{n} x_{ij} = a_i \quad \text{for } i = 1, 2, \dots, m$$
- **Demand Constraints (Linear):**
  $$\sum_{i=1}^{m} x_{ij} = b_j \quad \text{for } j = 1, 2, \dots, n$$
- **Non-negativity Restriction:**
  $$x_{ij} \ge 0 \quad \text{for all } i, j$$

Since the objective function and all constraints are linear equations/inequalities and the decision variables are non-negative, the Transportation Problem is a special case of an L.P.P.

---

### Ques 4: Show that the Assignment Problem (A.P.) is a special case of the Transportation Problem.

**Answer:**
An Assignment Problem (A.P.) involves assigning $n$ jobs to $n$ workers (or machines) on a one-to-one basis to minimize total cost or time.

It is a special case of the Transportation Problem (T.P.) because:
1. **Equal Sources and Destinations:** In T.P., we have $m$ sources and $n$ destinations. In A.P., $m = n$ (number of workers equals number of jobs).
2. **Unit Supply and Demand:** In T.P., supply is $a_i$ and demand is $b_j$. In A.P., every supply $a_i = 1$ (each worker can do only 1 job) and every demand $b_j = 1$ (each job needs only 1 worker).
3. **Binary Decision Variables:** In A.P., $x_{ij}$ can only be $0$ or $1$ ($1$ if worker $i$ gets job $j$, and $0$ otherwise).

Therefore, putting $m = n$ and $a_i = b_j = 1$ into a Transportation Problem directly gives an Assignment Problem.

---

### Ques 5: Give the mathematical formulation and difference between a Transportation Problem (T.P.) and an Assignment Problem (A.P.).

**Answer:**
**Mathematical Formulation of T.P.:**
$$\text{Minimize } Z = \sum_{i=1}^{m} \sum_{j=1}^{n} c_{ij} x_{ij}$$
Subject to: $\sum_{j=1}^{n} x_{ij} = a_i$, $\sum_{i=1}^{m} x_{ij} = b_j$, and $x_{ij} \ge 0$.

**Mathematical Formulation of A.P.:**
$$\text{Minimize } Z = \sum_{i=1}^{n} \sum_{j=1}^{n} c_{ij} x_{ij}$$
Subject to: $\sum_{j=1}^{n} x_{ij} = 1$, $\sum_{i=1}^{n} x_{ij} = 1$, and $x_{ij} \in \{0, 1\}$.

**Differences:**

| Feature | Transportation Problem (T.P.) | Assignment Problem (A.P.) |
| :--- | :--- | :--- |
| **Matrix Shape** | Can be rectangular ($m \times n$) or square. | Always square ($n \times n$). |
| **Supply & Demand** | Can be any positive numbers ($a_i, b_j$). | Always equal to $1$ ($a_i = 1, b_j = 1$). |
| **Allocation** | One source can supply multiple destinations. | Strictly one-to-one assignment. |
| **Number of Allocations** | $m + n - 1$ basic allocations. | Exactly $n$ allocations. |
| **Solving Method** | NWCM, LCM, VAM, and MODI method. | Hungarian Method. |

---

### Ques 6: Prove that a Transportation Problem (T.P.) always possesses a feasible solution.

**Answer:**
A balanced Transportation Problem has $\sum_{i=1}^{m} a_i = \sum_{j=1}^{n} b_j = K$ (where $K > 0$).

To prove a feasible solution always exists, we can construct one explicitly. Define:
$$x_{ij} = \frac{a_i b_j}{K} \quad \text{for all } i, j$$

Let's check if this satisfies all constraints:
1. **Non-negativity:** Since $a_i > 0$, $b_j > 0$, and $K > 0$, clearly $x_{ij} \ge 0$.
2. **Supply Constraint:**
   $$\sum_{j=1}^{n} x_{ij} = \sum_{j=1}^{n} \frac{a_i b_j}{K} = \frac{a_i}{K} \sum_{j=1}^{n} b_j = \frac{a_i}{K} \cdot K = a_i$$
3. **Demand Constraint:**
   $$\sum_{i=1}^{m} x_{ij} = \sum_{i=1}^{m} \frac{a_i b_j}{K} = \frac{b_j}{K} \sum_{i=1}^{m} a_i = \frac{b_j}{K} \cdot K = b_j$$

Since $x_{ij} = \frac{a_i b_j}{K}$ satisfies all supply, demand, and non-negativity constraints, a balanced T.P. **always** possesses a feasible solution.

---

### Ques 7: If a Transportation Problem has $m$ factories and $2$ retail shops, what is the number of variables and what is the number of constraints?

**Answer:**
Here, the number of sources (factories) is $m$, and the number of destinations (retail shops) is $n = 2$.
- **Number of Variables:** $m \times n = m \times 2 = 2m$ variables.
- **Number of Constraints:** $m + n = m + 2$ constraints. *(Note: Out of these $m+2$ constraints, only $m+1$ are linearly independent).*

---

### Ques 8: List the various methods that can be used for obtaining an initial basic feasible solution for a Transportation Problem, and describe any one with an example.

**Answer:**
**Methods to find an Initial Basic Feasible Solution (IBFS):**
1. North-West Corner Method (NWCM)
2. Least Cost Method (LCM) / Matrix Minima Method
3. Vogel's Approximation Method (VAM)

**Description of North-West Corner Method (NWCM):**
- **Step 1:** Start at the top-left corner cell (North-West corner) of the transportation table.
- **Step 2:** Allocate as much as possible to this cell, which is $\min(\text{Supply}, \text{Demand})$.
- **Step 3:** Subtract the allocated amount from both the row supply and column demand.
- **Step 4:** Cross out the row or column whose supply or demand becomes $0$. Move right (if column is crossed out) or down (if row is crossed out).
- **Step 5:** Repeat until all supplies and demands are satisfied.

**Simple Example:**
Suppose 2 factories ($S_1, S_2$) have supplies $20$ and $30$, and 2 shops ($D_1, D_2$) have demands $25$ and $25$.
1. Start at $(S_1, D_1)$: Supply $= 20$, Demand $= 25$. Allocate $\min(20, 25) = 20$. Row $S_1$ is exhausted. Remaining demand for $D_1 = 5$.
2. Move down to $(S_2, D_1)$: Supply $= 30$, Demand $= 5$. Allocate $\min(30, 5) = 5$. Column $D_1$ is satisfied. Remaining supply for $S_2 = 25$.
3. Move right to $(S_2, D_2)$: Supply $= 25$, Demand $= 25$. Allocate $25$. Both are satisfied.

Allocations: $x_{11} = 20, x_{21} = 5, x_{22} = 25$.

---

### Ques 9: Show that the Transportation Problem (T.P.) and Assignment Problem (A.P.) can be regarded as particular cases of L.P.P.

**Answer:**
An L.P.P. requires a linear objective function, linear constraints, and non-negative decision variables.
- **For T.P.:** The objective function $\text{Min } Z = \sum \sum c_{ij}x_{ij}$ is linear. The supply constraints $\sum_j x_{ij} = a_i$ and demand constraints $\sum_i x_{ij} = b_j$ are linear equations, and $x_{ij} \ge 0$. Thus, T.P. is a special L.P.P.
- **For A.P.:** It is a T.P. with $m = n$ and $a_i = b_j = 1$. Its objective function $\text{Min } Z = \sum \sum c_{ij}x_{ij}$ and constraints $\sum_j x_{ij} = 1$, $\sum_i x_{ij} = 1$ are all linear, with $x_{ij} \ge 0$ (and integer $0$ or $1$). Thus, A.P. is also a special case of L.P.P.

---

### Ques 10: Develop a mathematical model of a balanced Transportation Problem. Prove that it always possesses a feasible solution.

**Answer:**
*(Note: This combines parts of Ques 3 and Ques 6).*

**Mathematical Model:**
Let there be $m$ origins with supplies $a_1, \dots, a_m$ and $n$ destinations with demands $b_1, \dots, b_n$.
- **Balance Condition:** $\sum_{i=1}^{m} a_i = \sum_{j=1}^{n} b_j = K$
- **Objective:** $\text{Minimize } Z = \sum_{i=1}^{m} \sum_{j=1}^{n} c_{ij} x_{ij}$
- **Constraints:**
  $$\sum_{j=1}^{n} x_{ij} = a_i \quad (i = 1, \dots, m)$$
  $$\sum_{i=1}^{m} x_{ij} = b_j \quad (j = 1, \dots, n)$$
  $$x_{ij} \ge 0$$

**Proof of Feasible Solution:**
Choose $x_{ij} = \frac{a_i b_j}{K}$.
- Since $a_i, b_j, K > 0$, $x_{ij} \ge 0$.
- Row sum: $\sum_{j=1}^{n} \frac{a_i b_j}{K} = \frac{a_i}{K} \sum_{j=1}^{n} b_j = \frac{a_i}{K} (K) = a_i$.
- Column sum: $\sum_{i=1}^{m} \frac{a_i b_j}{K} = \frac{b_j}{K} \sum_{i=1}^{m} a_i = \frac{b_j}{K} (K) = b_j$.
Hence, a feasible solution always exists.

---

### Ques 11: What is the problem studied in game theory? Also define the following: a) Competitive Game, b) Pure Strategies, c) Mixed Strategies, d) Rectangular Game, e) Payoff Matrix.

**Answer:**
**Problem studied in Game Theory:**
Game theory studies decision-making in situations of **conflict and competition**, where two or more rational opponents (players) try to maximize their own gain (or minimize their loss), and the outcome depends on the choices made by all players.

- **a) Competitive Game:** A situation where there are a finite number of competitors (players), each has a finite number of possible actions (strategies), and the outcome (gain or loss) depends on the combination of choices made by all players.
- **b) Pure Strategies:** A decision rule where a player always chooses **one specific course of action** (with probability $1$) regardless of what the opponent does.
- **c) Mixed Strategies:** A decision rule where a player randomly chooses between two or more pure strategies according to **fixed probabilities** (whose sum is $1$) to keep the opponent guessing.
- **d) Rectangular Game:** Another name for a **two-person zero-sum game**, because the payoffs can be represented in a rectangular matrix (rows for Player A, columns for Player B).
- **e) Payoff Matrix:** A table showing the gains (or losses) of Player A for every possible combination of strategies chosen by Player A and Player B.

---

### Ques 12: Explain the Maximin and Minimax principle used in Game Theory.

**Answer:**
These principles are used by conservative (risk-averse) players to make the safest possible decision:
- **Maximin Principle (for Maximizing Player A):** Player A looks at the **minimum** possible gain they could get from each of their strategies (row minimums). Then, they choose the strategy that gives the **maximum** of these minimum gains. In short: *maximize your minimum guaranteed gain*.
- **Minimax Principle (for Minimizing Player B):** Player B looks at the **maximum** possible loss they could suffer from each of their strategies (column maximums). Then, they choose the strategy that gives the **minimum** of these maximum losses. In short: *minimize your maximum possible loss*.

---

### Ques 13: Differentiate between a strictly determinable game and a non-determinable game.

**Answer:**

| Feature | Strictly Determinable Game | Non-Determinable Game |
| :--- | :--- | :--- |
| **Saddle Point** | Has a saddle point ($\text{Maximin} = \text{Minimax}$). | Does **not** have a saddle point ($\text{Maximin} \neq \text{Minimax}$). |
| **Strategy Used** | Players use **Pure Strategies**. | Players use **Mixed Strategies** (probabilities). |
| **Value of Game ($v$)** | Equal to the saddle point value. | Lies strictly between Maximin and Minimax values. |
| **Solving Method** | Directly solved by finding the saddle point. | Solved using Algebraic, Graphical, Dominance, or L.P.P. methods. |

---

### Ques 14: Explain best strategy on the basis of the minimax criterion of optimality.

**Answer:**
According to the **Minimax Criterion of Optimality**, a player should act rationally by assuming the opponent is intelligent and will always try to inflict the worst possible outcome on them.
- Therefore, the **best strategy** for Player A is the one that guarantees the highest possible minimum payoff (**Maximin**).
- The **best strategy** for Player B is the one that limits their maximum possible loss to the lowest possible value (**Minimax**).
- If $\text{Maximin} = \text{Minimax}$, this equilibrium point is the optimal solution, and neither player has any reason to change their strategy.

---

### Ques 15: Define the terms maximin element, minimax element, and saddle point of the payoff matrix of a two-person zero-sum game.

**Answer:**
- **Maximin Element:** The largest value among all the row minimums of the payoff matrix. Mathematically: $\max_i (\min_j a_{ij})$.
- **Minimax Element:** The smallest value among all the column maximums of the payoff matrix. Mathematically: $\min_j (\max_i a_{ij})$.
- **Saddle Point:** An element in the payoff matrix that is simultaneously the **smallest in its row** and the **largest in its column**. At a saddle point, $\text{Maximin} = \text{Minimax} = \text{Value of the game } (v)$.

---

### Ques 16: Show how a game can be formulated as an L.P.P.

**Answer:**
Consider an $m \times n$ payoff matrix $[a_{ij}]$ for Player A. First, ensure all entries $a_{ij} > 0$ (if not, add a positive constant $K$ to all entries so that the game value $v > 0$).

**For Player A (Maximizing Player):**
Player A chooses probabilities $p_1, p_2, \dots, p_m$ ($\sum p_i = 1$) to maximize $v$ such that:
$$\sum_{i=1}^{m} a_{ij} p_i \ge v \quad \text{for all } j = 1, \dots, n$$
Divide by $v$ and let $X_i = \frac{p_i}{v}$. Since $\sum p_i = 1$, we have $\sum X_i = \frac{1}{v}$. Maximizing $v$ is the same as minimizing $\frac{1}{v}$.
- **Objective:** $\text{Minimize } Z_A = X_1 + X_2 + \dots + X_m$
- **Constraints:** $\sum_{i=1}^{m} a_{ij} X_i \ge 1$ for all $j = 1, \dots, n$, and $X_i \ge 0$.

**For Player B (Minimizing Player):**
Let $Y_j = \frac{q_j}{v}$. Minimizing $v$ is the same as maximizing $\frac{1}{v}$.
- **Objective:** $\text{Maximize } Z_B = Y_1 + Y_2 + \dots + Y_n$
- **Constraints:** $\sum_{j=1}^{n} a_{ij} Y_j \le 1$ for all $i = 1, \dots, m$, and $Y_j \ge 0$.

---

### Ques 17: Discuss the equivalence of a matrix game and the problem of a Linear Programming Problem (L.P.P.).

**Answer:**
Every two-person zero-sum matrix game can be converted into a pair of **Primal-Dual Linear Programming Problems**, and vice-versa:
1. Player A's problem (finding optimal mixed strategy to maximize $v$) becomes the **Primal L.P.P.** (minimization problem).
2. Player B's problem (finding optimal mixed strategy to minimize $v$) becomes the **Dual L.P.P.** (maximization problem).
3. By the **Duality Theorem of L.P.P.**, the optimal objective value of the Primal equals the optimal objective value of the Dual ($\min Z_A = \max Z_B = \frac{1}{v}$).
4. This directly proves the **Minimax Theorem of Game Theory**, meaning every finite matrix game has an optimal solution and a unique value $v$.

---

### Ques 18: Explain the concept of Integer Programming (I.P.). Give any approach to solve an integer programming problem.

**Answer:**
**Integer Programming (I.P.):**
Integer Programming is a special type of Linear Programming Problem where some or all of the decision variables are restricted to take **only integer (whole number) values** (e.g., $0, 1, 2, 3, \dots$). You cannot buy $2.5$ airplanes or hire $3.7$ workers.
- **Pure I.P.:** All variables must be integers.
- **Mixed I.P.:** Only some variables must be integers.
- **Zero-One I.P.:** Variables can only be $0$ or $1$.

**Approaches to solve I.P.:**
1. **Gomory's Cutting Plane Method**
2. **Branch and Bound Method**

---

### Ques 19: Explain the cutting plane method of solving an Integer Programming (I.P.) problem.

**Answer:**
**Gomory's Cutting Plane Method** solves an I.P. problem by gradually "cutting off" the non-integer parts of the feasible region without removing any valid integer solutions.

**Steps:**
1. **Ignore Integer Restrictions:** Solve the problem as a normal L.P.P. using the Simplex Method.
2. **Check for Integers:** If all decision variables in the optimal solution are integers, stop—you have the optimal answer.
3. **Select a Fractional Row:** If any basic variable has a fractional value, pick the row with the largest fractional part.
4. **Formulate the Gomory Cut:** Separate each number in that row into its integer and positive fractional parts, and write a new constraint (the **cutting plane**) that eliminates the current fractional solution.
5. **Add Cut & Re-solve:** Add this new constraint to the Simplex table and solve using the **Dual Simplex Method**.
6. **Repeat:** Repeat steps 2–5 until an all-integer optimal solution is obtained.

---

### Ques 20: Describe any method of solving an Integer Programming Problem (I.P.P.).

**Answer:**
**Branch and Bound Method:**
This is a "divide and conquer" method used for both Pure and Mixed I.P. problems.

**Steps:**
1. **Relaxation:** Ignore the integer requirement and solve the L.P.P. normally. This gives an initial **upper bound** (for maximization).
2. **Check Optimality:** If the solution is all integers, it is optimal. Stop.
3. **Branching:** Pick a variable $x_k$ that has a fractional value (say $x_k = 3.6$). Split the problem into two sub-problems by adding two mutually exclusive constraints:
   - Sub-problem 1: $x_k \le 3$
   - Sub-problem 2: $x_k \ge 4$
4. **Bounding & Fathoming:** Solve each sub-problem as an L.P.P. Stop exploring a branch (fathom it) if:
   - It has no feasible solution, OR
   - Its solution is all integers (update the best integer solution found so far), OR
   - Its objective value is worse than the best integer solution already found.
5. **Repeat:** Continue branching on remaining sub-problems until all branches are fathomed. The best integer solution found is the optimal answer.

---

### Ques 21: What is the main disadvantage of the Branch and Bound method?

**Answer:**
The main disadvantage of the Branch and Bound method is that it can be **computationally very slow and requires a huge amount of memory** for large problems. Because each fractional variable splits the problem into two new sub-problems, the number of sub-problems (the search tree) can grow **exponentially** in the worst case.

---

### Ques 22: What is a queueing problem? Explain queueing system, transient state, and steady state.

**Answer:**
- **Queueing Problem:** A problem that occurs whenever the demand for a service exceeds the current capacity to provide that service, resulting in customers having to wait in a line (queue). The goal is to balance the **cost of waiting** against the **cost of providing extra service**.
- **Queueing System:** A system consisting of arriving customers, a waiting line (queue), a service discipline (like First-Come-First-Served), and one or more service channels (servers).
- **Transient State:** A state where the behavior of the queueing system (like queue length or waiting time) **depends on time** and the initial state of the system (usually right after the system opens).
- **Steady State:** A state reached after the system has been operating for a long time, where the probabilities of the system's behavior become **independent of time** and initial conditions.

---

### Ques 23: Write various characteristics of a queueing system. Give some important applications of queueing theory.

**Answer:**
**Characteristics of a Queueing System:**
1. **Arrival Pattern:** How customers arrive (e.g., random/Poisson process, arrival rate $\lambda$).
2. **Service Pattern:** How long service takes (e.g., Exponential distribution, service rate $\mu$).
3. **Queue Discipline:** The order in which customers are served (e.g., FIFO/FCFS, LIFO, Priority).
4. **System Capacity:** Maximum number of customers allowed in the system (finite or infinite).
5. **Number of Service Channels:** Single server or multiple servers (in parallel or series).
6. **Customer Behavior:** Balking (refusing to join), Reneging (leaving the line), Jockeying (switching lines).

**Applications of Queueing Theory:**
- **Telecommunications:** Managing call centers and network data packets.
- **Traffic Control:** Designing traffic lights, toll booths, and airport runways.
- **Healthcare:** Scheduling hospital beds, emergency rooms, and clinic appointments.
- **Retail & Banking:** Determining the number of cashiers or bank tellers needed.
- **Computing:** CPU task scheduling and web server load balancing.

---

### Ques 24: State when a model is called a Pure Birth Process in Queueing Theory.

**Answer:**
A queueing model is called a **Pure Birth Process** when **only arrivals (births) are allowed** in the system and **no departures (deaths) take place**. In other words, the service rate $\mu = 0$, and the number of customers in the system can only increase over time. (Example: A Poisson arrival process).

---

### Ques 25: Show that inter-arrival times are distributed exponentially if arrival is a Poisson process. Prove the converse also.

**Answer:**
**Part 1: Poisson Arrivals $\implies$ Exponential Inter-arrival Times**
In a Poisson process with arrival rate $\lambda$, the probability of $n$ arrivals in time $t$ is:
$$P_n(t) = \frac{(\lambda t)^n e^{-\lambda t}}{n!}$$
Let $T$ be the inter-arrival time (time between two consecutive arrivals). The event that $T > t$ is the same as having **zero arrivals** in time $t$:
$$P(T > t) = P_0(t) = \frac{(\lambda t)^0 e^{-\lambda t}}{0!} = e^{-\lambda t}$$
Therefore, the Cumulative Distribution Function (CDF) is:
$$F(t) = P(T \le t) = 1 - P(T > t) = 1 - e^{-\lambda t}$$
Differentiating with respect to $t$ gives the Probability Density Function (PDF):
$$f(t) = \frac{d}{dt} F(t) = \lambda e^{-\lambda t}, \quad t \ge 0$$
This is the **Exponential Distribution** with parameter $\lambda$.

**Part 2: Converse (Exponential Inter-arrival Times $\implies$ Poisson Arrivals)**
If inter-arrival time $T$ follows an exponential distribution, $f(t) = \lambda e^{-\lambda t}$.
For a very small time interval $\Delta t$:
- Probability of $1$ arrival in $\Delta t$: $P(T \le \Delta t) = 1 - e^{-\lambda \Delta t} \approx \lambda \Delta t$.
- Probability of $0$ arrivals in $\Delta t$: $P(T > \Delta t) = e^{-\lambda \Delta t} \approx 1 - \lambda \Delta t$.
- Because the exponential distribution is **memoryless**, arrivals in non-overlapping intervals are independent.
These are the exact axioms of a **Poisson Process**, which leads to $P_n(t) = \frac{(\lambda t)^n e^{-\lambda t}}{n!}$.

---

### Ques 26: For the $M/M/1$ queueing system, find: a) Expected value of queue length, b) Probability distribution of waiting time $w$.

**Answer:**
In an $M/M/1$ system, let $\lambda$ be the arrival rate, $\mu$ be the service rate, and traffic intensity $\rho = \frac{\lambda}{\mu} < 1$. The steady-state probability of $n$ customers in the system is $P_n = (1 - \rho)\rho^n$.

**a) Expected Value of Queue Length ($L_q$):**
The number of customers in the queue is $n - 1$ (for $n \ge 1$).
$$L_q = \sum_{n=1}^{\infty} (n - 1) P_n = \sum_{n=1}^{\infty} n P_n - \sum_{n=1}^{\infty} P_n$$
Since $\sum_{n=1}^{\infty} n P_n = L_s = \frac{\rho}{1 - \rho}$ and $\sum_{n=1}^{\infty} P_n = 1 - P_0 = \rho$:
$$L_q = \frac{\rho}{1 - \rho} - \rho = \frac{\rho^2}{1 - \rho} = \frac{\lambda^2}{\mu(\mu - \lambda)}$$

**b) Probability Distribution of Waiting Time $w$ (in the system):**
If a customer arrives and finds $n$ customers ahead of them, their total time in the system $w$ is the sum of $n+1$ independent exponential service times (which follows a Gamma distribution). Summing over all $n \ge 0$:
$$\psi(w) = \sum_{n=0}^{\infty} P_n \cdot \frac{\mu(\mu w)^n e^{-\mu w}}{n!} = \sum_{n=0}^{\infty} (1 - \rho)\rho^n \frac{\mu(\mu w)^n e^{-\mu w}}{n!}$$
$$= \mu(1 - \rho)e^{-\mu w} \sum_{n=0}^{\infty} \frac{(\rho \mu w)^n}{n!} = (\mu - \lambda)e^{-\mu w} e^{\lambda w}$$
$$\psi(w) = (\mu - \lambda)e^{-(\mu - \lambda)w}, \quad w > 0$$
Thus, waiting time in the system follows an **Exponential Distribution** with parameter $(\mu - \lambda)$.

---

### Ques 27: Explain a queueing system with Poisson input and exponential waiting/service time with a single channel. Also determine the average length of the waiting line and average waiting time.

**Answer:**
This is the standard **$M/M/1 : (\infty / \text{FCFS})$** queueing model:
- **Poisson Input ($M$):** Customers arrive randomly at an average rate of $\lambda$ per unit time.
- **Exponential Service ($M$):** Service times are independent and exponentially distributed with an average rate of $\mu$ per unit time (where $\lambda < \mu$).
- **Single Channel ($1$):** There is only one server serving one customer at a time on a First-Come, First-Served basis.

**Key Formulas (using $\rho = \frac{\lambda}{\mu}$):**
1. **Average length of the waiting line (Queue Length, $L_q$):**
   $$L_q = \frac{\lambda^2}{\mu(\mu - \lambda)}$$
2. **Average waiting time in the queue ($W_q$):** By Little's Law ($W_q = \frac{L_q}{\lambda}$):
   $$W_q = \frac{\lambda}{\mu(\mu - \lambda)}$$
3. **Average waiting time in the system ($W_s$):**
   $$W_s = W_q + \frac{1}{\mu} = \frac{1}{\mu - \lambda}$$

---

### Ques 28: Define inventory. What are the different types of inventory in industries? Why is it important to control inventory?

**Answer:**
**Inventory:**
Inventory is the physical stock of idle resources (materials, goods, or supplies) held by a business to meet future production or customer demand.

**Types of Inventory in Industries:**
1. **Raw Materials:** Basic inputs waiting to be processed (e.g., steel, wood, cotton).
2. **Work-in-Progress (WIP):** Partially finished goods currently on the factory floor.
3. **Finished Goods:** Completed products ready to be sold to customers.
4. **MRO Supplies (Maintenance, Repair, and Operations):** Tools, spare parts, lubricants, and office supplies used to keep the factory running.

**Why Inventory Control is Important:**
- Prevents **stockouts** (running out of items), which keeps customers happy and production running smoothly.
- Avoids **overstocking**, which ties up cash, wastes storage space, and risks spoilage or obsolescence.
- Minimizes total operating costs (ordering + holding costs).

---

### Ques 29: Explain clearly the various costs that are involved in an inventory problem with a suitable example. How are they interrelated?

**Answer:**
**Types of Inventory Costs:**
1. **Ordering / Setup Cost ($C_o$):** Fixed cost of placing an order (paperwork, delivery fees) or setting up a machine.
2. **Holding / Carrying Cost ($C_h$):** Cost of storing items in a warehouse (rent, insurance, electricity, spoilage, tied-up capital).
3. **Shortage / Stockout Cost ($C_s$):** Penalty cost when an item is out of stock (lost sales, unhappy customers, rush shipping).
4. **Purchase / Item Cost ($C$):** The actual price paid to buy the product.

**Example:**
A bakery buying flour pays a delivery fee every time it orders (**Ordering Cost**), pays for dry storage space (**Holding Cost**), and loses customers if it runs out of flour to bake bread (**Shortage Cost**).

**How they are interrelated:**
- Ordering **large quantities** less often **reduces Ordering Cost**, but **increases Holding Cost** (more items to store).
- Ordering **small quantities** frequently **reduces Holding Cost**, but **increases Ordering Cost** and the risk of **Shortage Cost**.
- The goal of inventory management is to find the sweet spot that minimizes the **total combined cost**.

---

### Ques 30: What are the advantages and disadvantages of increased inventory?

**Answer:**
**Advantages of Increased Inventory:**
- **No Stockouts:** Always able to meet sudden spikes in customer demand.
- **Bulk Discounts:** Buying in large quantities often lowers the unit price.
- **Smooth Production:** Factories don't have to stop due to missing raw materials.
- **Lower Ordering Costs:** Fewer orders need to be placed per year.

**Disadvantages of Increased Inventory:**
- **High Holding Costs:** More money spent on warehouse rent, insurance, and staff.
- **Tied-up Capital:** Cash is locked in stock instead of being invested elsewhere.
- **Risk of Spoilage & Obsolescence:** Perishable goods may rot, and tech/fashion items may go out of style.

---

### Ques 31: What are the basic ideas involved in the EOQ (Economic Order Quantity) concept?

**Answer:**
**EOQ (Economic Order Quantity)** is the ideal order size a company should buy to **minimize its total annual inventory cost** (Ordering Cost + Holding Cost).

**Basic Ideas / Assumptions:**
1. Demand ($D$) is known, constant, and continuous throughout the year.
2. Lead time (time between placing and receiving an order) is zero or constant.
3. Shortages are not allowed.
4. Replenishment is instantaneous (the entire order arrives at once).
5. The optimal point occurs exactly where **Annual Ordering Cost $=$ Annual Holding Cost**.

---

### Ques 32: Derive the EOQ model for an inventory problem when shortages are not allowed.

**Answer:**
Let:
- $D =$ Annual demand
- $Q =$ Order quantity (lot size)
- $C_o =$ Ordering cost per order
- $C_h =$ Holding cost per unit per year

**Step 1: Find Annual Ordering Cost**
- Number of orders per year $= \frac{D}{Q}$
- $\text{Annual Ordering Cost} = \frac{D}{Q} \cdot C_o$

**Step 2: Find Annual Holding Cost**
- Since inventory drops uniformly from $Q$ to $0$, the average inventory is $\frac{Q}{2}$.
- $\text{Annual Holding Cost} = \frac{Q}{2} \cdot C_h$

**Step 3: Total Annual Cost ($TC$)**
$$TC(Q) = \frac{D}{Q} C_o + \frac{Q}{2} C_h$$

**Step 4: Minimize $TC(Q)$ using Calculus**
Differentiate $TC(Q)$ with respect to $Q$ and set it to $0$:
$$\frac{d(TC)}{dQ} = -\frac{D C_o}{Q^2} + \frac{C_h}{2} = 0$$
$$\frac{C_h}{2} = \frac{D C_o}{Q^2} \implies Q^2 = \frac{2 D C_o}{C_h}$$
$$Q^* = \sqrt{\frac{2 D C_o}{C_h}}$$

*(Checking the second derivative: $\frac{d^2(TC)}{dQ^2} = \frac{2 D C_o}{Q^3} > 0$, which confirms this is a minimum).*

---

### Ques 33: Discuss the impact on lot size if shortages are allowed.

**Answer:**
When shortages (backorders) are allowed with a shortage cost $C_s$ per unit per year, the optimal lot size formula becomes:
$$Q^*_{\text{shortage}} = \sqrt{\frac{2 D C_o}{C_h}} \cdot \sqrt{\frac{C_h + C_s}{C_s}}$$

**Impact on Lot Size:**
- Since $\frac{C_h + C_s}{C_s} > 1$, the optimal lot size **$Q^*$ increases** compared to the standard EOQ model without shortages.
- **Why?** Allowing temporary shortages reduces the average amount of physical inventory held in the warehouse, which lowers holding costs and makes it economical to order in larger batches less frequently.
- Note: As $C_s \to \infty$ (shortages become infinitely expensive/not allowed), $\sqrt{\frac{C_h + C_s}{C_s}} \to 1$, bringing us back to the basic EOQ formula.

---

### Ques 34: What is N.L.P.P. (Non-Linear Programming Problem)? State the Kuhn-Tucker necessary conditions for an optimal solution to a problem.

**Answer:**
**Non-Linear Programming Problem (N.L.P.P.):**
An optimization problem where the **objective function**, **one or more constraints**, or **both** are **non-linear** (e.g., contain terms like $x^2, xy, \sin x, e^x$).

**Kuhn-Tucker (KKT) Necessary Conditions:**
Consider the maximization problem:
$$\text{Maximize } Z = f(X)$$
Subject to $m$ inequality constraints: $g_i(X) \le 0$ for $i = 1, 2, \dots, m$.

Form the Lagrangian function:
$$L(X, \lambda) = f(X) - \sum_{i=1}^{m} \lambda_i g_i(X)$$

The **Kuhn-Tucker necessary conditions** for a local maximum are:
1. **Stationarity:** $\frac{\partial L}{\partial x_j} = \frac{\partial f}{\partial x_j} - \sum_{i=1}^{m} \lambda_i \frac{\partial g_i}{\partial x_j} = 0$ for all $j = 1, \dots, n$.
2. **Complementary Slackness:** $\lambda_i g_i(X) = 0$ for all $i = 1, \dots, m$.
3. **Primal Feasibility:** $g_i(X) \le 0$ for all $i = 1, \dots, m$.
4. **Dual Feasibility:** $\lambda_i \ge 0$ for all $i = 1, \dots, m$.

---

### Ques 35: Describe a Quadratic Programming Problem (Q.P.P.) and outline a method of solving it.

**Answer:**
**Quadratic Programming Problem (Q.P.P.):**
A Q.P.P. is a special type of Non-Linear Programming Problem where:
- The **objective function is quadratic** (contains squared terms like $x_1^2$ or cross-product terms like $x_1 x_2$).
- All **constraints are strictly linear**.

**General Form:**
$$\text{Maximize } Z = C X + \frac{1}{2} X^T Q X$$
Subject to $A X \le b$ and $X \ge 0$ (where $Q$ is a symmetric matrix).

**Method of Solving Q.P.P. (Wolfe's Modified Simplex Method):**
1. **Convert Constraints:** Add slack variables to turn all linear inequality constraints into equalities.
2. **Apply Kuhn-Tucker Conditions:** Write down the KKT necessary conditions for the Q.P.P. Because the objective is quadratic and constraints are linear, the KKT conditions turn out to be a system of **linear equations** (plus complementary slackness).
3. **Introduce Artificial Variables:** Add artificial variables to the KKT equations to get an initial basic feasible solution.
4. **Solve using Modified Simplex:** Minimize the sum of artificial variables using the Two-Phase Simplex Method, with one extra rule (**restricted entry**): never allow a variable and its complementary slack/Lagrange multiplier to be in the basis at the same time.
5. **Optimal Solution:** When all artificial variables become $0$, the resulting values of $X$ give the optimal solution to the Q.P.P.