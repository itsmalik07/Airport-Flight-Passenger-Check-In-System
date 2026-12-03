# ======================================================================
# __init__.py -> makes the folder "airport_system" a PACKAGE.
# ======================================================================
# TODO (Deliverable 5): import your functions so main.py can use them.
# If you rename a function in functions.py, rename it here too.

from .functions import (
    show_menu,
    print_boarding_pass,
    calculate_baggage,
    get_flight_status,
    airport_fee,        # the lambda (anonymous) function
)
