# app/services/shortcode.py
import random, string


def generate_short_code(lengthL:int = 6 ):
    """Random short code generate karne ke liye function"""
    chars = string.ascii_letters + string.digits
    return ''.join(random.choices(chars, k=lengthL))