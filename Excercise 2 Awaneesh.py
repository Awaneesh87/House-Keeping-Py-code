# Module 2 - Exercise 1 - Awaneesh
# Hazel's Housecleaning Service Charges
# This version includes one function (module)

# ---------------------------------------
# Function: calculate_bathroom_cost
# This function receives the number of bathrooms
# and returns the total cost to clean them.
# ---------------------------------------
def calculate_bathroom_cost(number_of_bathrooms):
    BATHROOM_RATE = 15
    return number_of_bathrooms * BATHROOM_RATE


# ---------------------------------------
# Main Program
# ---------------------------------------

BASE_SERVICE_CHARGE = 40
OTHER_ROOM_RATE = 10

# Collect input
customer_last_name = input("Enter the customer's last name: ")

number_of_bathrooms = int(input("Enter the number of bathrooms to be cleaned: "))
number_of_other_rooms = int(input("Enter the number of other rooms to be cleaned: "))

# Use the function to calculate bathroom cost
bathroom_cost = calculate_bathroom_cost(number_of_bathrooms)

# Calculate other room cost
other_room_cost = number_of_other_rooms * OTHER_ROOM_RATE

# Calculate total
total_cost = BASE_SERVICE_CHARGE + bathroom_cost + other_room_cost

# Display results
print("\n--- Hazel's Housecleaning Service Summary ---")
print("Customer Last Name:", customer_last_name)

print("Number of Bathrooms:", number_of_bathrooms)
print("Bathroom Cleaning Cost: $", bathroom_cost)

print("Number of Other Rooms:", number_of_other_rooms)
print("Other Room Cleaning Cost: $", other_room_cost)

print("Base Service Charge: $", BASE_SERVICE_CHARGE)
print("Total Amount Due: $", total_cost)

print("\nThe program is complete. Thank you for using Hazel's Housecleaning Service.")
