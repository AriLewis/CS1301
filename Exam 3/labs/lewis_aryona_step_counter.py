'''
Program: Step Counter
Author: Aryona Lewis
Description: Convert steps to miles using the steps_to_miles() function, exception, and NegativeValueError
'''


class NegativeValueError(Exception):
    pass


def steps_to_miles(steps):
    try:
        steps = int(steps)
    except ValueError:
        raise ValueError("Exception: Non-Numeric Value Entered.")

    if steps < 0:
        raise NegativeValueError("Exception: Negative Step Count Entered.")

    return steps / 2000


steps = input("Enter # of Steps:> ")

try:
    miles = steps_to_miles(steps)
    print(f"{miles:.2f} miles")
except (ValueError, NegativeValueError) as error:
    print(error)
