def check_divisibility(num, divisor):
    # Task 1
    if not isinstance(num, (int, float)) or not isinstance(divisor, (int, float)):
        raise TypeError("Both num and divisor must be numeric (int or float).")
    if divisor == 0:
        raise ValueError("Divisor cannot be zero.")
    return num % divisor == 0

#Task 2
print("The numbers are checking : -10,2")
print(check_divisibility(-10,2))
print("\nThe numbers are checking : -7,3")
print(check_divisibility(-7,3))