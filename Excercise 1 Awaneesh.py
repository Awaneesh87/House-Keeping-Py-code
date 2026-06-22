# Hazel's Housecleaning Service Charges
# Module 2 - Exercise 1 - Awaneesh

# -----------------------------
# Declare variables (Python does not require types)
# -----------------------------
# customer_last_name : string
# number_of_bathrooms : integer
# number_of_other_rooms : integer
# bathroom_cost : integer
# other_room_cost : integer
# total_cost : integer

BASE_SERVICE_CHARGE = 40
BATHROOM_RATE = 15
OTHER_ROOM_RATE = 10

# -----------------------------
# Collect input
# -----------------------------
customer_last_name = input("Enter the customer's last name: ")

number_of_bathrooms = int(input("Enter the number of bathrooms to be cleaned: "))
number_of_other_rooms = int(input("Enter the number of other rooms to be cleaned: "))

# -----------------------------
# Calculations
# -----------------------------
bathroom_cost = number_of_bathrooms * BATHROOM_RATE
other_room_cost = number_of_other_rooms * OTHER_ROOM_RATE
total_cost = BASE_SERVICE_CHARGE + bathroom_cost + other_room_cost

# -----------------------------
# Output
# -----------------------------
print("\n--- Hazel's Housecleaning Service Summary ---")
print("Customer Last Name:", customer_last_name)

print("Number of Bathrooms:", number_of_bathrooms)
print("Bathroom Cleaning Cost: $", bathroom_cost)

print("Number of Other Rooms:", number_of_other_rooms)
print("Other Room Cleaning Cost: $", other_room_cost)

print("Base Service Charge: $", BASE_SERVICE_CHARGE)
print("Total Amount Due: $", total_cost)

print("\nThe program is complete. Thank you for using Hazel's Housecleaning Service.")
