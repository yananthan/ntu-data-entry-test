def swap(x, y):

    #Task 1
    # Check if x and y are numeric
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1
    # Perform the swap using arithmetic operations
    # Example: If x=5, y=10
    x = x + y  # x becomes 15
    y = x - y  # y becomes 15 - 10 = 5 (original x)
    x = x - y  # x becomes 15 - 5 = 10 (original y)
    print(f"Swapped values: x = {x}, y = {y}")
    return

if __name__ == "__main__":
    #Task 2
    # Test cases
    print("Input values: Apple,10")
    print(swap("Apple",10))
    print("Input values: 9,17")
    print(swap(9,10))

   