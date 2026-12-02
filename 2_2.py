
from itertools import permutations

# Processing times
machine_1 = {
    1: 5, 2: 9, 3: 4,
    4: 7, 5: 8, 6: 6
}

machine_2 = {
    1: 7, 2: 4, 3: 8,
    4: 3, 5: 9, 6: 5
}

remaining_jobs = set(machine_1)

front = []
back = []

# Apply Johnson's Rule
while remaining_jobs:

    candidates = []

    for job in remaining_jobs:
        candidates.append((machine_1[job], job, 1))
        candidates.append((machine_2[job], job, 2))

    processing_time, job, machine = min(candidates)

    if machine == 1:
        front.append(job)
    else:
        back.append(job)

    remaining_jobs.remove(job)

sequence = front + back[::-1]


# Generate processing schedule
def build_schedule(job_sequence):

    end_1 = 0
    end_2 = 0
    schedule = []

    for job in job_sequence:

        start_1 = end_1
        end_1 = start_1 + machine_1[job]

        start_2 = max(end_1, end_2)
        end_2 = start_2 + machine_2[job]

        schedule.append(
            (job, start_1, end_1, start_2, end_2)
        )

    return schedule, end_2


schedule, elapsed_time = build_schedule(sequence)

print("Optimal job sequence:",
      " -> ".join(map(str, sequence)))

print("\nPROCESSING SCHEDULE (HOURS)")

print(
    f"{'Job':<6}"
    f"{'M1 Start':>10}"
    f"{'M1 Finish':>12}"
    f"{'M2 Start':>10}"
    f"{'M2 Finish':>12}"
)

for job, s1, e1, s2, e2 in schedule:

    print(
        f"{job:<6}"
        f"{s1:>10}"
        f"{e1:>12}"
        f"{s2:>10}"
        f"{e2:>12}"
    )

# Idle time
idle_1 = elapsed_time - sum(machine_1.values())
idle_2 = elapsed_time - sum(machine_2.values())

print("\nMinimum total elapsed time:",
      elapsed_time, "hours")

print("Machine I idle time:", idle_1, "hours")
print("Machine II idle time:", idle_2, "hours")


# Verify against every possible sequence
verified_minimum = min(
    build_schedule(order)[1]
    for order in permutations(machine_1)
)

print("\nMinimum from exhaustive verification:",
      verified_minimum, "hours")

print("Optimality verified:",
      elapsed_time == verified_minimum)
