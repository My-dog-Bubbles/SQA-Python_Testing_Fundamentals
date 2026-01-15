import math

def calculate_discount(price, is_member):
    """
    Returns the discounted price.
    Members receive a 10% discount.
    """
    if is_member:
        if price>0:
            return price*0.90 #was minusing by .10 instead of 10 wich gave tou 99.9 when you wanted 99.9
        else:
            raise ValueError("you can't have a negative price") # throw a value error if the price is 0 or below
    return price