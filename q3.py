def update_dictionary(dct, key, value):
    #Task 1
    if key in dct:
        print(f"Key '{key}' already exists. Original value: {dct[key]}")
    dct[key] = value
    return dct

if __name__ == "__main__":
    # Task 2:
    # Case1: Add a new key-value pair
    Case1_dict = {}
    print("Case1")
    print(f"Original dictionary: {Case1_dict}")
    print("Adding New Key-Value")
    Case1_dict = update_dictionary(Case1_dict, "name", "Alice")
    print(f"Updated dictionary: {Case1_dict}")
    # Case2: Add a new key-value pair
    Case2_dict = {"age": 25}
    print("\nCase2")
    print(f"Original dictionary: {Case2_dict}")
    print("Adding New Key-Value")
    Case2_dictt = update_dictionary(Case2_dict, "name", "Alice")
    print(f"Updated dictionary: {Case2_dict}")

 