# ======================================================================
# functions.py -> MODULE with all functions for the
# "Smart Airport Flight & Passenger Check-In System"
# ======================================================================
import re   # for the regular expression (Deliverable 8)

# ----------------------------------------------------------------------
# SECTION A: DATA COLLECTIONS (Deliverable 6 - 2 marks)
# ----------------------------------------------------------------------
# LIST: stores each passenger who has checked in.
#   Idea: each item can be a passenger name or a small string/record.
checked_in_passengers = []

# DICTIONARY: flight number -> flight details.
#   TODO: add 3-4 flights of your own. Example shape:
#   flights = {
#       "WY123": {"destination": "Dubai",  "gate": "A1", "status": "On time"},
#       "WY456": {"destination": "London", "gate": "B4", "status": "Delayed"},
#   }
flights = {}

# TODO: you need AT LEAST 4 methods in total (anywhere in the functions below).
#   List methods:  append()  sort()  remove()  pop()  insert()
#   Dict methods:  get()  keys()  values()  items()  update()
#   Suggested: flights.get(...)  checked_in_passengers.append(...)
#              checked_in_passengers.sort()  flights.items()


# ----------------------------------------------------------------------
# SECTION B: FUNCTIONS (Deliverable 2 - 5 marks)
# ----------------------------------------------------------------------

# FUNCTION 1: VOID, NO parameters  (prints only, no return)
# TODO: print a welcome banner, e.g. "=== Smart Airport Check-In System ==="
#       and a short list of what the system does.
def show_menu():
    pass


# FUNCTION 2: VOID, 2+ parameters, ONE with a DEFAULT value
# Suggested parameters: (name, flight_no, travel_class, gate="TBA")
# TODO 1 (Regex - Deliverable 8): check flight_no matches the pattern
#        2 capital letters + 3 or 4 digits, e.g. WY123.
#        Hint: re.match(r"^[A-Z]{2}\d{3,4}$", flight_no)
#        If it does not match, print "Invalid flight number" and stop (return).
# TODO 2 (Chained condition #1 - Deliverable 3): use if / elif / else on
#        travel_class to set the boarding group:
#        "F" -> "Group 1 (First)", "B" -> "Group 2 (Business)", else Economy.
# TODO 3 (Collections - Deliverable 6): use flights.get(flight_no) to find the
#        destination, and checked_in_passengers.append(name).
# TODO 4: print a nice boarding pass (name, flight, destination, gate, group).
def print_boarding_pass(name, flight_no, travel_class, gate="TBA"):
    pass


# FUNCTION 3: FRUITFUL, 2+ parameters, MULTIPLE return values
# Suggested parameters: (num_bags, weight_per_bag, travel_class)
# Suggested returns:    total_weight, excess_fee   (e.g. return a, b)
# TODO 1 (Exception handling - Deliverable 7): wrap float()/int() conversion
#        in try / except ValueError, print a friendly message, and return 0, 0.
# TODO 2 (Chained condition #2 - Deliverable 3): baggage allowance by class
#        using if / elif / else (e.g. F = 40 kg, B = 30 kg, E = 20 kg).
# TODO 3 (for loop + break/continue - Deliverable 4): loop through each bag
#        (for bag in range(1, num_bags + 1)), add its weight to the total.
#        Use `continue` to skip a bag with weight 0, OR `break` if a bag is
#        over a maximum limit (e.g. 32 kg per bag is too heavy).
# TODO 4: excess_fee = (total_weight - allowance) * rate, but never below 0.
def calculate_baggage(num_bags, weight_per_bag, travel_class):
    pass


# FUNCTION 4: FRUITFUL, NO parameters
# TODO: return a status summary, e.g. a string like
#       "Passengers checked in: 3"  using len(checked_in_passengers),
#       or return the sorted list of checked-in passengers.
def get_flight_status():
    pass


# FUNCTION 5: ANONYMOUS (lambda) function
# TODO: replace with your own idea. Examples:
#       airport_fee = lambda ticket_price: ticket_price * 0.05   (service fee)
#       kg_to_lb    = lambda kg: kg * 2.2046
airport_fee = lambda amount: amount
