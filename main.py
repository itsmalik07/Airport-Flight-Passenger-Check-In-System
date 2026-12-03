# ======================================================================
# main.py -> RUN THIS FILE.
# Course: CSPG1205 Introduction to Programming      Group: 4
# Members: (write names here)
# System: Smart Airport Flight & Passenger Check-In System
# ======================================================================

# ----------------------------------------------------------------------
# SECTION 1: IMPORT THE PACKAGE AND MODULE (Deliverable 5)
# ----------------------------------------------------------------------
import airport_system
from airport_system import functions

# ----------------------------------------------------------------------
# SECTION 2: SETUP DATA
# ----------------------------------------------------------------------
# TODO: fill the flights dictionary with 3-4 flights of your own
# (keep it in functions.py, or add flights here with functions.flights.update({...})
#  which also counts as a dictionary method).

# ----------------------------------------------------------------------
# SECTION 3: SHOW MENU (Function 1)
# ----------------------------------------------------------------------
# functions.show_menu()

# ----------------------------------------------------------------------
# SECTION 4: USER INPUTS (Deliverable 1 - need at least 6)
# ----------------------------------------------------------------------
# TODO: ask for each input with input(). Suggested 7:
# name         = input("Passenger name: ")
# email        = input("Email address: ")
# flight_no    = input("Flight number (e.g. WY123): ").upper()
# travel_class = input("Class (E/B/F): ").upper()
# num_bags     = input("Number of checked bags: ")
# bag_weight   = input("Weight of each bag (kg): ")
# age          = input("Passenger age: ")
# NOTE: keep num_bags and bag_weight as text here; convert them with
#       int()/float() INSIDE calculate_baggage so the try/except can catch errors.

# ----------------------------------------------------------------------
# SECTION 5: CALL ALL FUNCTIONS (Deliverables 2 and 5)
# ----------------------------------------------------------------------
# Function 3 - receives TWO values back:
# total_weight, excess_fee = functions.calculate_baggage(num_bags, bag_weight, travel_class)
# print("Total weight:", total_weight, "kg | Excess fee: OMR", excess_fee)

# Function 5 - lambda:
# print("Service fee:", functions.airport_fee(excess_fee))

# Function 2 - call once with the default gate and once with your own gate:
# functions.print_boarding_pass(name, flight_no, travel_class)
# functions.print_boarding_pass(name, flight_no, travel_class, "A5")

# Function 4 - no parameters, returns a value:
# print(functions.get_flight_status())

# ----------------------------------------------------------------------
# SECTION 6: TEST YOUR OUTPUT (Deliverable 9)
# ----------------------------------------------------------------------
# TODO: run these test cases and screenshot them for your report/viva:
#   1. Valid flight number + 2 normal bags
#   2. Invalid flight number (e.g. "123AB")      -> regex message
#   3. Letters as bag weight (e.g. "abc")        -> try/except message
#   4. Overweight bags                           -> excess fee
