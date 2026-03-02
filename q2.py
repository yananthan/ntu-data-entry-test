def find_and_replace(lst, find_val, replace_val):
    #Task 1
    if not isinstance(lst, list):
        print("Error: The first argument 'lst' must be a list.")
        return None
    for i in range(len(lst)):
        if lst[i] == find_val:
            lst[i] = replace_val
    return lst

if __name__ == "__main__":
    #Task 2
    # Basic replacement
    my_list_1 =  [1, 2, 3, 4, 2, 2]
    print("Case1")
    print(f"Original list 1: {my_list_1}")
    modified_list_1 = find_and_replace(my_list_1, 2,5)
    print(f"Modified list 1: {modified_list_1}\n")
    my_list_2 =  ["apple", "banana", "apple"]
    print("\nCase2")
    print(f"Original list 2: {my_list_2}")
    modified_list_2 = find_and_replace(my_list_2, "apple", "orange")
    print(f"Modified list 2 : {modified_list_2}\n")

 

 