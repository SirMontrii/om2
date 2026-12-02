
import math

# Given data
annual_demand = 10000
ordering_cost = 10
unit_price = 20

holding_rate = 0.20
backorder_rate = 0.25

# Annual costs per unit
holding_cost = holding_rate * unit_price

backorder_cost = backorder_rate * unit_price


# EOQ with planned shortages
order_quantity = math.sqrt(
    (2 * ordering_cost * annual_demand *
     (holding_cost + backorder_cost))
    / (holding_cost * backorder_cost)
)

maximum_inventory = (
    order_quantity * backorder_cost
    / (holding_cost + backorder_cost)
)

maximum_backorder = (
    order_quantity * holding_cost
    / (holding_cost + backorder_cost)
)


# Annual relevant costs with backordering
annual_ordering_cost = (
    ordering_cost * annual_demand / order_quantity
)

annual_holding_cost = (
    holding_cost * maximum_inventory**2
    / (2 * order_quantity)
)

annual_shortage_cost = (
    backorder_cost * maximum_backorder**2
    / (2 * order_quantity)
)

total_cost_with_backordering = (
    annual_ordering_cost
    + annual_holding_cost
    + annual_shortage_cost
)


# EOQ without backordering
order_quantity_without_backorder = math.sqrt(
    2 * ordering_cost * annual_demand / holding_cost
)

total_cost_without_backordering = (
    ordering_cost * annual_demand
    / order_quantity_without_backorder
    +
    holding_cost * order_quantity_without_backorder / 2
)


# Annual saving
annual_saving = (
    total_cost_without_backordering
    - total_cost_with_backordering
)


# Display results
print("EOQ MODEL WITH PLANNED BACKORDERING")

print(f"Annual holding cost per unit: Rs. {holding_cost:.2f}")

print(f"Annual backorder cost per unit: Rs. {backorder_cost:.2f}")

print(f"Optimal order quantity: {order_quantity:.2f} units")

print(f"Maximum backorder quantity: {maximum_backorder:.2f} units")

print(f"Maximum inventory quantity: {maximum_inventory:.2f} units")


print("\nANNUAL RELEVANT COST WITH BACKORDERING")

print(f"Ordering cost: Rs. {annual_ordering_cost:.2f}")

print(f"Holding cost: Rs. {annual_holding_cost:.2f}")

print(f"Backorder cost: Rs. {annual_shortage_cost:.2f}")

print(f"Total relevant cost: Rs. {total_cost_with_backordering:.2f}")


print("\nWITHOUT BACKORDERING")

print(f"EOQ: {order_quantity_without_backorder:.2f} units")

print(f"Total relevant cost: Rs. {total_cost_without_backordering:.2f}")


print("\nDECISION")

print(f"Annual cost saving from backordering: Rs. {annual_saving:.2f}")

if annual_saving > 0:
    print("Backordering is recommended.")
else:
    print("Backordering is not recommended.")
