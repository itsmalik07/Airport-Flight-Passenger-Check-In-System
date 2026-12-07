import re

# List of passengers who have checked in
checked_in_passengers = []

# Dictionary of available flights
flights = {
    "WY123": {"destination": "Dubai", "gate": "A1", "status": "On time"},
    "WY456": {"destination": "London", "gate": "B4", "status": "Delayed"},
    "WY789": {"destination": "Cairo", "gate": "C2", "status": "On time"},
}


# Function 1: void, no parameters
def show_menu():
    print("=" * 40)
    print("  SMART AIRPORT CHECK-IN SYSTEM")
    print("=" * 40)
    print("Available flights:")
    for number, info in flights.items():
        print(f"  {number} -> {info['destination']} ({info['status']})")
    print("-" * 40)


# Function 2: void, with a default parameter (gate)
def print_boarding_pass(name, flight_no, travel_class, gate="TBA"):
    # Regular expression: 2 capital letters + 3 or 4 digits
    if not re.match(r"^[A-Z]{2}\d{3,4}$", flight_no):
        print("Invalid flight number format (example: WY123).")
        return

    flight = flights.get(flight_no)
    if flight is None:
        print("Flight not found.")
        return

    # Chained condition: boarding group by class
    if travel_class == "F":
        group = "Group 1 (First Class)"
    elif travel_class == "B":
        group = "Group 2 (Business Class)"
    else:
        group = "Group 3 (Economy Class)"

    if gate == "TBA":
        gate = flight["gate"]

    checked_in_passengers.append(name)

    print("\n------ BOARDING PASS ------")
    print("Passenger  :", name)
    print("Flight     :", flight_no)
    print("Destination:", flight["destination"])
    print("Gate       :", gate)
    print("Boarding   :", group)
    print("Status     :", flight["status"])
    print("---------------------------")


# Function 3: fruitful, 3 parameters, returns two values
def calculate_baggage(num_bags, weight_per_bag, travel_class):
    # Exception handling: text instead of numbers
    try:
        num_bags = int(num_bags)
        weight_per_bag = float(weight_per_bag)
    except ValueError:
        print("Error: bags and weight must be numbers.")
        return 0, 0

    # Chained condition: allowance by class
    if travel_class == "F":
        allowance = 40
    elif travel_class == "B":
        allowance = 30
    else:
        allowance = 20

    total_weight = 0
    for bag in range(1, num_bags + 1):
        if weight_per_bag <= 0:
            continue                      # skip empty bags
        if bag > 5:
            print("Maximum 5 bags allowed. Extra bags not accepted.")
            break                         # stop at the limit
        total_weight += weight_per_bag

    excess_weight = total_weight - allowance
    if excess_weight > 0:
        excess_fee = excess_weight * 3    # 3 OMR per extra kg
    else:
        excess_fee = 0

    return total_weight, excess_fee


# Function 4: fruitful, no parameters
def get_flight_status():
    checked_in_passengers.sort()
    count = len(checked_in_passengers)
    return f"Passengers checked in: {count} {checked_in_passengers}"


# Function 5: anonymous (lambda) function - 5% service fee
airport_fee = lambda amount: amount * 0.05
