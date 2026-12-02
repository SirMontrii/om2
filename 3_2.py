
# Mean inter-arrival and service times
mean_interarrival_minutes = 10
mean_service_minutes = 3

# Convert into hourly rates
arrival_rate = 60 / mean_interarrival_minutes
service_rate = 60 / mean_service_minutes

if arrival_rate >= service_rate:
    raise ValueError(
        "The M/M/1 system is not stable."
    )

# Utilization factor
rho = arrival_rate / service_rate

# (a) Probability of waiting
probability_of_waiting = rho

# (b) Average queue length
Lq = rho**2 / (1 - rho)

probability_queue_nonempty = rho**2

average_nonempty_queue_length = (
    Lq / probability_queue_nonempty
)

# (c) Find arrival rate for 3-minute waiting
target_wait_hours = 3 / 60

required_arrival_rate = (
    target_wait_hours * service_rate**2
    / (1 + target_wait_hours * service_rate)
)

flow_increase = required_arrival_rate - arrival_rate

percentage_increase = (
    flow_increase / arrival_rate * 100
)

new_mean_interarrival_minutes = (
    60 / required_arrival_rate
)

# (d) Fraction of time telephone is busy
fraction_of_day_in_use = rho

# Display results
print("TELEPHONE BOOTH QUEUEING MODEL")

print(f"Arrival rate: {arrival_rate:.2f} customers/hour")
print(f"Service rate: {service_rate:.2f} customers/hour")

print("\n(a) Probability that an arriving customer has to wait")
print(f"{probability_of_waiting:.4f}")

print("\n(b) Average length of a non-empty queue")

print(f"Average queue length (Lq): {Lq:.4f}")

print(f"Probability queue is non-empty: "
      f"{probability_queue_nonempty:.4f}")

print(f"Conditional average queue length: "
      f"{average_nonempty_queue_length:.4f}")

print("\n(c) Customer-flow increase needed for Wq = 3 minutes")

print(f"Required arrival rate: {required_arrival_rate:.2f}")

print(f"Increase in flow: {flow_increase:.2f} customers/hour")

print(f"Percentage increase: {percentage_increase:.2f}%")

print(f"New mean inter-arrival time: "
      f"{new_mean_interarrival_minutes:.2f} minutes")

print("\n(d) Fraction of the day the telephone is in use")

print(f"{fraction_of_day_in_use:.4f}")

print(f"Percentage: {fraction_of_day_in_use * 100:.2f}%")
