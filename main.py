# Course: CSPG1205 Introduction to Programming   
# Project: Smart Airport Flight & Passenger Check-In System
# Members: Malik Almamari

import airport_system
from airport_system import functions

# Show the menu
functions.show_menu()

# 7 user inputs
name = input("Passenger name: ")
email = input("Email address: ")
flight_no = input("Flight number (e.g. WY123): ").upper()
travel_class = input("Class (E = Economy, B = Business, F = First): ").upper()
num_bags = input("Number of checked bags: ")
bag_weight = input("Weight of each bag (kg): ")
age = input("Passenger age: ")

# Baggage (returns two values)
total_weight, excess_fee = functions.calculate_baggage(num_bags, bag_weight, travel_class)
print("\nTotal baggage weight:", total_weight, "kg")
print("Excess baggage fee:", excess_fee, "OMR")

# Lambda: 5% service fee on the excess fee
print("Service fee:", functions.airport_fee(excess_fee), "OMR")

# Boarding pass: default gate, then a custom gate
functions.print_boarding_pass(name, flight_no, travel_class)
functions.print_boarding_pass(name + " (re-print)", flight_no, travel_class, "D7")

# Flight status
print("\n" + functions.get_flight_status())
print("Confirmation will be sent to:", email, "| Age:", age)
