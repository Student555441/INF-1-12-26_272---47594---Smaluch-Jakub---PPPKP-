def sign(value):
    if value > 0:
        return 1
    elif value < 0:
        return -1
    else:
        return 0
    # Return -1, 0, or 1 based on value.
    pass


def absolute_value(value):
    if value >= 0:
        return value
    else:
        return value * -1
    
    # Return value without its sign.
    pass


def max_of_two(a, b):
    if a > b:
        return a
    else:
        return b
    # Return the larger value. 
    pass


def grade(score):
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    else:
        return "F" 
    # Return A for scores of 90 or more.
    # Return B for scores of 80 or more.
    # Return C for scores of 70 or more.
    # Return D for scores of 60 or more.
    # Return F for lower scores.
    pass


def fizz_buzz(value):
    if value % 3 == 0 and value % 5 == 0:
        return "FizzBuzz"
    if value % 3 == 0:
        return "Fizz"
    if value % 5 == 0: 
        return "Buzz"
    else:
        return value
    # Return FizzBuzz for multiples of 3 and 5.
    # Return Fizz for multiples of 3.
    # Return Buzz for multiples of 5.
    # Return the value otherwise.
    pass


def classify_temperature(temperature):
    if temperature < 15:
        return "cold"
    elif temperature >= 15 and temperature < 25:
        return "warm"
    elif temperature >= 25:
        return "hot"
        
    # Return cold below 15, warm from 15 to below 25, hot from 25 up.
    pass


def clamp_to_limit(value, limit):
    if value > limit:
        return limit
    else:
        return value
    
    # If value is greater than limit, replace it with limit. Return value.
    # A single if without else - nothing happens when the condition is False.
    pass


def is_leap_year(year):
    if year % 4 == 0 and year % 100 != 0:
        return True
    elif year % 400 == 0:
        return True
    else:
        return False 

    # Return True for years divisible by 4, except years divisible by 100 that are not divisible by 400.
    # Use one condition combining and/or/not.
    pass


def ticket_price(age, is_student):
    if age < 18:
        return 5
    elif is_student:
        return 10
    else:
        return 20
        
  
    # Return 5 for age below 18. Otherwise check is_student inside that branch (nested if):
    # return 10 for students and 20 for everyone else.
    pass


def http_status(code):
    match code:
        case 200:
            return "OK"
        case 404:
            return "Not Found"
        case 500 | 502 | 503:
            return "Server Error"
        case c if 400 <= c <= 500:
            return "Client Error"
        case _:
            return "Unknown" 
    # Use match/case: 200 -> "OK", 404 -> "Not Found", 500 | 502 | 503 -> "Server Error",
    # any other code from 400 to 499 -> "Client Error" (a case with a guard: case c if ...),
    # anything else -> "Unknown" (the wildcard case _).
    pass
