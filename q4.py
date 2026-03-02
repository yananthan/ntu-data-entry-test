def string_reverse(s):
    #Task 1
    if not isinstance(s, str):
        print("Error: Input must be a string.")
        return None
    return s[::-1]

if __name__ == "__main__":
    # Task 2
    print("String Revers")
    # Case 1 : "Hello World"
    test_str1 = "Hello World"
    print("Case1")
    reversed_str1 = string_reverse(test_str1)
    if reversed_str1 is not None:
        print(f"Original: '{test_str1}' -> Reversed: '{reversed_str1}'")
    # Case 2 : "Python"
    test_str2 = "Python"
    print("Case2")
    reversed_str2 = string_reverse(test_str2)
    if reversed_str2 is not None:
        print(f"Original: '{test_str2}' -> Reversed: '{reversed_str2}'")

   

 