# Complete Exam Study Guide: Queueing Theory & Inventory Management

---

# Part 1: Queueing Theory

Queueing theory is the mathematical study of waiting lines (queues). Whenever customers arrive at a service point (like a ticket window) faster than they can be served, a line forms. If they arrive too slowly, the server sits idle. Queueing theory helps us calculate probabilities for queue length, waiting time, and how busy the server is.

## 1. Types & Characteristics of a Queueing System

### Three Structural Types
* **Single Queue, Single Server:** One line feeding into one counter (e.g., a single ATM).
* **Single Queue, Multiple Servers:** One common line feeding into multiple parallel counters (e.g., airport check-in or bank tellers).
* **Multiple Queues, Multiple Servers:** Separate lines for separate counters (e.g., supermarket billing lanes).

### Four Core Characteristics (Important for Short-Note Questions)
1. **Input (Arrival Pattern):** How customers arrive. Usually random, described by the probability distribution of **inter-arrival times** (time between two consecutive arrivals).
2. **Service Mechanism:** How long service takes. Can be constant or random; the two most common distributions are **Negative Exponential** and **Erlang (Gamma)**.
3. **Queue Discipline:** The rule for picking the next customer:
   * **FIFO / FCFS:** First In, First Out / First Come, First Served *(most common in exams)*.
   * **LIFO / FILO:** Last In, First Out / First In, Last Out.
   * **SIRO:** Service In Random Order.
4. **Size of Population (Customer Source):** Total pool of potential customers. Usually assumed **infinite** to keep the math manageable.

### Three Main Problems We Solve
1. **Queue Length Distribution:** Probability of having $n$ customers in the queue (or zero queue).
2. **Waiting Time Distribution:** Time spent waiting before service starts:
   $$\text{Total Time in System } (W) = \text{Waiting Time in Queue } (W_q) + \text{Service Time}$$
3. **Busy Period Distribution:** The continuous time interval from when a server starts serving an arriving customer until the system becomes completely empty again.

---

## 2. System States (High-Yield Exam Concept)

Let $P_n(t)$ be the probability that there are $n$ customers in the system at time $t$.
* **Transient State:** System behavior depends on time $t$ (usually right after opening, before things settle).
* **Steady State:** The system stabilizes, and probabilities no longer depend on time $t$. Mathematically:
  $$\lim_{t \to \infty} P_n(t) = P_n \quad \text{and} \quad \lim_{t \to \infty} \frac{dP_n(t)}{dt} = P_n'(t) = 0$$
  > **Exam Tip:** In almost every derivation, you get steady-state equations by setting the derivative $P_n'(t) = 0$.
* **Explosive State:** Occurs when the arrival rate is greater than the service rate ($\lambda > \mu$). The queue grows infinitely long ($n \to \infty$) and a steady state is never reached.

---

## 3. Kendall's Notation & Lee's Extension

A queueing model is written in shorthand using **Kendall's Notation**: $a / b / c$, and extended by **Lee's Extension** to $(a/b/c) : (d/e)$.

| Symbol | Meaning | Common Codes to Memorize |
| :--- | :--- | :--- |
| **$a$** | Arrival distribution | **$M$** = Markovian (Poisson arrivals / Exponential inter-arrival)<br>**$D$** = Deterministic (Constant time)<br>**$E_k$** = $k$-Erlang distribution (sum of $k$ exponential phases)<br>**$G$** = General (arbitrary) distribution |
| **$b$** | Service time distribution | Same codes as above ($M, D, E_k, G$) |
| **$c$** | Number of parallel servers | $1, 2, \dots, c$ |
| **$d$** | Maximum system capacity | Queue + Service (e.g., $\infty$ or finite $k$) |
| **$e$** | Queue discipline | FCFS / FIFO, LIFO, SIRO |

* **Key Fact about $E_k$:** As $k \to \infty$, the $k$-Erlang distribution's Laplace transform approaches $e^{-s/\lambda}$, which becomes the **Deterministic ($D$)** distribution.

---

## 4. Core Probability Distributions

* **Poisson Arrivals (Pure Birth Process):** If arrivals are completely random with rate $\lambda$, the probability of $n$ arrivals in time $t$ is:
  $$P_n(t) = \frac{(\lambda t)^n e^{-\lambda t}}{n!}, \quad n = 0, 1, 2, \dots$$
  * Mean $E(n) = \lambda t$, Variance $\text{Var}(n) = \lambda t$.
  * *Derivation Idea:* In a tiny interval $\Delta t$, $P(1 \text{ arrival}) = \lambda \Delta t$, $P(0 \text{ arrivals}) = 1 - \lambda \Delta t$, and $P(>1 \text{ arrival}) = O(\Delta t)$. Write $P_n(t+\Delta t) = P_n(t)(1-\lambda \Delta t) + P_{n-1}(t)\lambda \Delta t$, rearrange, divide by $\Delta t$, and take $\lim_{\Delta t \to 0}$ to get $P_n'(t) = -\lambda P_n(t) + \lambda P_{n-1}(t)$.
* **Exponential Inter-Arrival Time:** If arrivals follow Poisson($\lambda$), the time $T$ between two arrivals follows a Negative Exponential distribution:
  $$a(T) = \lambda e^{-\lambda T} \quad (\text{CDF: } A(T) = 1 - e^{-\lambda T})$$
  * Mean $= \frac{1}{\lambda}$, Variance $= \frac{1}{\lambda^2}$.
* **Exponential Service Time:** If service rate is $\mu$, service time $T$ has PDF $s(t) = \mu e^{-\mu t}$ and CDF $S(t) = 1 - e^{-\mu t}$, with Mean $= \frac{1}{\mu}$ and Variance $= \frac{1}{\mu^2}$.

---

## 5. The Four Queueing Models

### Model 1: $M/M/1$ (Single Server, Infinite Capacity)
Define **Traffic Intensity (Utilization Factor)**: $\rho = \frac{\lambda}{\mu}$. For steady state, **$\rho < 1$ is mandatory**.
* **Steady-State Probabilities:**
  $$p_0 = 1 - \rho \quad \text{(probability system is empty)}$$
  $$p_n = (1 - \rho)\rho^n \quad \text{(probability of } n \text{ customers in system)}$$
* **Measures of Effectiveness (MUST MEMORIZE):**
  * Expected customers in system: $L = \frac{\rho}{1 - \rho} = \frac{\lambda}{\mu - \lambda}$
  * Expected customers in queue: $L_q = \frac{\rho^2}{1 - \rho} = \frac{\lambda^2}{\mu(\mu - \lambda)}$
  * Expected waiting time in system: $W = \frac{1}{\mu(1 - \rho)} = \frac{1}{\mu - \lambda}$
  * Expected waiting time in queue: $W_q = \frac{\rho}{\mu(1 - \rho)} = \frac{\lambda}{\mu(\mu - \lambda)}$
  * Waiting time distribution: $W_q(0) = 1 - \rho$, and $W_q(t) = 1 - \rho e^{-\mu(1-\rho)t}$ for $t > 0$.

> **Exam Shortcut — Little's Law & Key Relations:**
> $$L = \lambda W \qquad L_q = \lambda W_q \qquad W = W_q + \frac{1}{\mu} \qquad L = L_q + \frac{\lambda}{\mu} \qquad W_q = \frac{L}{\mu}$$

### Model 2: $M/M/1/k$ (Single Server, Finite Capacity $k$)
Once $k$ customers are in the system, new arrivals are turned away. Because capacity is finite, **$\rho$ does not need to be $< 1$**.
* **Steady-State Probability:**
  $$p_n = \begin{cases} \frac{(1 - \rho)\rho^n}{1 - \rho^{k+1}}, & \rho \neq 1 \\ \frac{1}{k+1}, & \rho = 1 \end{cases}$$
* **Measures of Effectiveness:**
  $$L = \frac{\rho[1 - (k+1)\rho^k + k\rho^{k+1}]}{(1 - \rho^{k+1})(1 - \rho)}, \qquad L_q = L - \frac{\rho(1 - \rho^k)}{1 - \rho^{k+1}}$$

### Model 3: $M/M/c$ (Multiple Parallel Servers, Infinite Capacity)
Derived using the **Birth-Death Process** with $\lambda_n = \lambda$ and $\mu_n = \min(n, c)\mu$. Let $r = \frac{\lambda}{\mu}$ and $\rho = \frac{r}{c} = \frac{\lambda}{c\mu} < 1$:
* **Steady-State Probability:**
  $$p_n = \begin{cases} \frac{r^n}{n!} p_0, & 1 \le n \le c \\ \frac{r^n}{c^{n-c} c!} p_0, & n \ge c \end{cases}$$
* **Measures of Effectiveness:**
  $$L_q = \left[ \frac{r^{c+1}/c}{c!(1 - r/c)^2} \right] p_0, \qquad L = r + L_q$$

### Model 4: $M/M/c/K$ (Multiple Servers, Finite Capacity $K$)
Combines $c$ servers with a hard cap of $K$ customers ($\lambda_n = 0$ for $n \ge K$):
$$p_n = \begin{cases} \frac{1}{n!}\left(\frac{\lambda}{\mu}\right)^n p_0, & 0 \le n < c \\ \frac{1}{c^{n-c} c!}\left(\frac{\lambda}{\mu}\right)^n p_0, & c \le n \le K \end{cases}$$

---

## 6. Queueing Theory Solved Numericals

### Problem 1: Classic $M/M/1$ Model
**Q:** Customers arrive at a single ticket counter at $\lambda = 6$/hour. Average service time is $8$ minutes. Find $\rho, p_0, L, L_q, W, W_q,$ and $p_2$.

**Solution:**
1. **Match time units:** $\lambda = 6$/hr. Service rate $\mu = \frac{60}{8} = 7.5$/hr.
2. **Traffic intensity & idle probability:**
   $$\rho = \frac{6}{7.5} = 0.8 \quad (< 1), \qquad p_0 = 1 - 0.8 = 0.2$$
3. **Expected customers:**
   $$L = \frac{6}{7.5 - 6} = 4 \text{ customers}, \qquad L_q = \frac{(0.8)^2}{1 - 0.8} = 3.2 \text{ customers}$$
4. **Expected waiting times:**
   $$W = \frac{1}{7.5 - 6} = \frac{2}{3} \text{ hr} = 40 \text{ min}, \qquad W_q = \frac{6}{7.5(1.5)} = \frac{8}{15} \text{ hr} = 32 \text{ min}$$
5. **Probability of 2 customers:**
   $$p_2 = (1 - \rho)\rho^2 = (0.2)(0.8)^2 = 0.128$$

### Problem 2: $M/M/1/k$ Finite Capacity
**Q:** A car wash holds a maximum of $k = 3$ cars. $\lambda = 2$/hr, $\mu = 4$/hr. Find $p_0, p_3,$ and $L$.

**Solution:**
* $\rho = \frac{2}{4} = 0.5$, $k = 3$.
* $p_0 = \frac{1 - 0.5}{1 - (0.5)^4} = \frac{0.5}{0.9375} = \frac{8}{15} \approx 0.533$
* $p_3 = p_0 \rho^3 = \frac{8}{15} \times \frac{1}{8} = \frac{1}{15} \approx 0.067$
* $L = \frac{0.5[1 - 4(0.125) + 3(0.0625)]}{(0.9375)(0.5)} = \frac{0.6875}{0.9375} \approx 0.733 \text{ cars}$

### Problem 3: $M/M/c$ Multi-Server
**Q:** A bank has $c = 2$ tellers, $\lambda = 6$/hr, $\mu = 6$/hr per teller. Find $p_0, L_q,$ and $L$.

**Solution:**
* $r = \frac{6}{6} = 1$, $\rho = \frac{r}{c} = 0.5 < 1$.
* $p_0 \left[ 1 + \frac{1}{1!} + \frac{1^2}{2!(1 - 0.5)} \right] = 1 \implies 3p_0 = 1 \implies p_0 = \frac{1}{3} \approx 0.333$.
* $L_q = \left[ \frac{1^3/2}{2!(0.5)^2} \right] \frac{1}{3} = 0.333 \text{ customers}$.
* $L = r + L_q = 1 + 0.333 = 1.333 \text{ customers}$.

---
---

# Part 2: Inventory / Production Management

Inventory Control (or Material Management) is the science of balancing **over-stocking** (tying up cash and warehouse space) and **under-stocking** (running out of goods and losing customers).

## 1. Foundations: Classification & Types

* **Direct Inventory** (becomes part of the final product): Raw materials, Work-in-Process (semi-finished goods), Finished goods.
* **Indirect Inventory** (helps manufacturing, not in final product): Oil, grease, lubricants, office supplies, maintenance tools.

### Five Types of Inventory Models
1. **Fluctuation (Safety) Stock:** Buffer against unpredictable demand or delivery delays.
2. **Anticipation Inventory:** Built up ahead of peak seasons, sales promos, or plant shutdowns.
3. **Cycle (Lot-Size) Inventory:** Buying/producing in batches larger than immediate need because consumption rate $\neq$ production rate.
4. **Transportation Inventory:** Goods currently in transit between locations.
5. **Decoupling Inventory:** Keeps different stages of manufacturing independent of each other.

### Two Core Inventory Decisions
1. **How much to order?** (Depends on Deterministic vs. Probabilistic demand, Instantaneous vs. Gradual supply, and Lead Time).
2. **When to order?** (Fixed Order System vs. Fixed Period System).

---

## 2. The Three Inventory Costs & Standard Notations

| Symbol | Name | What it Means | Key Exam Detail |
| :--- | :--- | :--- | :--- |
| **$C_1$ (or $C_h$)** | **Holding / Carrying Cost** | Cost to store **1 unit per unit time** (capital interest, rent, handling, insurance, deterioration). | If purchase price is $P$ and holding fraction is $i$, then **$C_1 = iP$**. |
| **$C_2$ (or $C_s$)** | **Shortage / Stock-out Cost** | Penalty for running out of stock. | **Backlog:** Varies with quantity *and* delay time.<br>**No-backlog:** Lost sale; varies with quantity only. |
| **$C_3$ (or $C_0$)** | **Set-up / Ordering Cost** | Fixed cost per order or machine set-up. | Independent of order size $q$. |

**Other Key Symbols:** $R$ = Demand rate, $K$ = Production rate, $D$ = Total demand over period $T$, $q$ = Order/Lot size, $t$ = Cycle time, $L$ = Lead time, $z$ = Order level (max stock when shortages are allowed).

---

## 3. Economic Ordering Quantity (EOQ) — Model I (No Shortages)

**EOQ ($q^*$)** is the order size that minimizes total inventory cost. Total cost is minimum at the exact point where **Carrying Cost = Ordering Cost**.

### Model I (a): Basic EOQ (Uniform Demand, Instantaneous Supply)
* **Cost Equation:** $C(q) = \frac{1}{2} q C_1 + \frac{R}{q} C_3$
* **Optimal Order Size (EOQ):** $q^* = \sqrt{\frac{2 R C_3}{C_1}}$
* **Minimum Total Cost:** $C_{\min} = \sqrt{2 C_1 C_3 R}$
* **Optimal Cycle Time:** $t^* = \frac{q^*}{R} = \sqrt{\frac{2 C_3}{R C_1}}$
* **Optimal Number of Orders:** $N = \frac{R}{q^*}$ (Days' supply per order: $d = \frac{365}{N}$)

### Model I (b): Different Demand Rates in Different Cycles
Total demand $D$ is fixed over total time $T$, while demand rate varies per cycle.
* **Shortcut:** Replace $R$ with the average demand rate $(D/T)$ in Model I (a):
  $$q^* = \sqrt{\frac{2 C_3 (D/T)}{C_1}}, \qquad C_{\min} \text{ (per unit time)} = \sqrt{2 C_1 C_3 (D/T)}$$

### Model I (c): Finite Production Rate (EPQ / Production Model)
Goods are produced at finite rate $K$ ($K > R$). Stock builds up at rate $(K - R)$ during $t_1$ and depletes at rate $R$ during $t_2$.
* **Maximum Inventory:** $Q = q\left(1 - \frac{R}{K}\right)$
* **Optimal Lot Size:** $q^* = \sqrt{\frac{2 R C_3}{C_1 (1 - R/K)}}$
* **Optimal Cycle Time:** $t^* = \sqrt{\frac{2 C_3}{C_1 R (1 - R/K)}}$
* **Minimum Cost:** $C_{\min} = \sqrt{2 C_1 \left(1 - \frac{R}{K}\right) C_3 R}$
* **Number of Cycles ($N$):** $N = \sqrt{\frac{R C_1 (1 - R/K)}{2 C_3}}$ (For multiple products $i$: $N = \sqrt{\frac{\sum [R_i C_1^{(i)} (1 - R_i/K_i)]}{2 \sum C_3^{(i)}}}$)

---

## 4. EOQ Models With Shortages — Model II

### Model II (a): Constant Scheduling Time ($t_p$ is fixed)
Since $t_p$ is fixed, $q_p = R t_p$ is fixed, and $C_3$ is constant.
* **Optimal Stock Level:** $z^* = \left(\frac{C_2}{C_1 + C_2}\right) q_p$
* **Minimum Cost:** $C_{\min} = \frac{1}{2} \left(\frac{C_1 C_2}{C_1 + C_2}\right) q_p$

### Model II (b): Variable Scheduling Time ($t$ is variable)
* **Optimal Order Quantity:** $q^* = \sqrt{\frac{2 R C_3 (C_1 + C_2)}{C_1 C_2}}$
* **Optimal Cycle Time:** $t^* = \sqrt{\frac{2 C_3 (C_1 + C_2)}{R C_1 C_2}}$
* **Minimum Cost:** $C_{\min} = \sqrt{2 C_1 C_3 R} \cdot \sqrt{\frac{C_2}{C_1 + C_2}}$ *(strictly less than Model I (a))*

### Model II (c): Production Lot Size with Shortages (Master Model)
Combines finite production rate $K$ and shortages $C_2$:
* **Optimal Lot Size:** $q^* = \sqrt{\frac{2 R C_3 (C_1 + C_2)}{C_1 C_2}} \cdot \sqrt{\frac{1}{1 - R/K}}$
* **Maximum Shortage Level:** $Q^* = \sqrt{\frac{2 R C_1 C_3 (1 - R/K)}{(C_1 + C_2) C_2}}$
* **Minimum Cost:** $C^* = \sqrt{\frac{2 R C_1 C_2 C_3 (1 - R/K)}{C_1 + C_2}}$

---

## 5. Master Cheat Sheet: Memorize All Inventory Formulas in 30 Seconds

Start with **Model I (a)** and apply two simple multipliers:
1. **Finite Production ($K$):** Multiply $C_1$ by $\left(1 - \frac{R}{K}\right)$.
2. **Shortages ($C_2$):** Multiply $C_1$ by $\left(\frac{C_2}{C_1 + C_2}\right)$.

| Model | $q^*$ (Optimal Quantity) | $C_{\min}$ (Minimum Cost) |
| :--- | :--- | :--- |
| **I (a) Basic EOQ** | $\sqrt{\frac{2 R C_3}{C_1}}$ | $\sqrt{2 C_1 C_3 R}$ |
| **I (c) Production (EPQ)** | $\sqrt{\frac{2 R C_3}{C_1}} \cdot \sqrt{\frac{1}{1 - R/K}}$ | $\sqrt{2 C_1 C_3 R} \cdot \sqrt{1 - \frac{R}{K}}$ |
| **II (b) EOQ + Shortages** | $\sqrt{\frac{2 R C_3}{C_1}} \cdot \sqrt{\frac{C_1 + C_2}{C_2}}$ | $\sqrt{2 C_1 C_3 R} \cdot \sqrt{\frac{C_2}{C_1 + C_2}}$ |
| **II (c) EPQ + Shortages** | $\sqrt{\frac{2 R C_3}{C_1}} \cdot \sqrt{\frac{1}{1 - R/K}} \cdot \sqrt{\frac{C_1 + C_2}{C_2}}$ | $\sqrt{2 C_1 C_3 R} \cdot \sqrt{1 - \frac{R}{K}} \cdot \sqrt{\frac{C_2}{C_1 + C_2}}$ |

---

## 6. Inventory Management Solved Numericals

### Problem 1: Basic EOQ — Model I (a)
**Q:** Annual demand $R = 4,000$ units, ordering cost $C_3 = 100$, unit price $P = 25$, annual carrying rate $i = 20\%$. Find $q^*, N, t^*,$ and $C_{\min}$.

**Solution:**
* $C_1 = i \times P = 0.20 \times 25 = 5$ per unit/year.
* $q^* = \sqrt{\frac{2 \times 4000 \times 100}{5}} = \sqrt{160,000} = 400 \text{ units}$
* $N = \frac{4000}{400} = 10 \text{ orders/year}$, $\quad t^* = \frac{365}{10} = 36.5 \text{ days}$
* $C_{\min} = \sqrt{2 \times 5 \times 100 \times 4000} = 2,000\text{/year}$
  *(Note: If asked for Total Annual Cost including purchase price, add $R \times P = 100,000$.)*

### Problem 2: Production / EPQ Model — Model I (c)
**Q:** $R = 10,000$/yr, $K = 20,000$/yr, $C_3 = 200$/run, $C_1 = 2$/unit/yr. Find $q^*, Q,$ and $C_{\min}$.

**Solution:**
* $1 - \frac{R}{K} = 1 - \frac{10,000}{20,000} = 0.5$
* $q^* = \sqrt{\frac{2 \times 10,000 \times 200}{2 \times 0.5}} = 2,000 \text{ units}$
* $Q = q^*\left(1 - \frac{R}{K}\right) = 2,000 \times 0.5 = 1,000 \text{ units}$
* $C_{\min} = \sqrt{2 \times 2 \times 0.5 \times 200 \times 10,000} = 2,000\text{/year}$

### Problem 3: EOQ with Shortages — Model II (b)
**Q:** $R = 15,000$/yr, $C_3 = 100$/order, $C_1 = 3$/unit/yr, $C_2 = 1$/unit/yr. Find $q^*, z^*,$ max shortage, and $C_{\min}$.

**Solution:**
* $q^* = \sqrt{\frac{2 \times 15,000 \times 100}{3}} \cdot \sqrt{\frac{3 + 1}{1}} = 1,000 \times 2 = 2,000 \text{ units}$
* $z^* = 2,000 \times \frac{1}{4} = 500 \text{ units}$, $\quad \text{Max Shortage} = 2,000 - 500 = 1,500 \text{ units}$
* $C_{\min} = \sqrt{2 \times 3 \times 100 \times 15,000} \cdot \sqrt{\frac{1}{4}} = 3,000 \times 0.5 = 1,500\text{/year}$

---

# Part 3: High-Yield Subjective Exam Questions & Tips

### Must-Prepare Theory & Derivations
* **Queueing Theory:**
  1. Explain **Kendall's Notation** $(a/b/c):(d/e)$ and characteristics of a queueing system.
  2. Derive the **Poisson arrival distribution** (Pure Birth Process) from differential-difference equations.
  3. Derive steady-state probabilities $p_n = (1-\rho)\rho^n$ and $L, L_q, W, W_q$ for the **$M/M/1$ model**.
* **Inventory Management:**
  1. Explain the **costs involved in inventory** ($C_1, C_2, C_3$) and types of inventory models.
  2. Derive the **Basic EOQ formula** ($q^* = \sqrt{2RC_3/C_1}$) using both algebraic and calculus methods (always draw the sawtooth triangle diagram!).
  3. Derive the **EPQ (Finite Production Rate)** or **EOQ with Shortages** formula.

### Quick Exam Sanity Checks
* **Match your time units!** If $\lambda$ is per hour, $\mu$ must be per hour. If $R$ is per year, $C_1$ and $C_2$ must be per year.
* In Inventory derivations, always start by drawing the **inventory-vs-time triangle diagram**—the cost equation comes directly from the area of those triangles ($\frac{1}{2} \times \text{base} \times \text{height}$).