def find_first_negative(lst):
    #task 1
    if not isinstance(lst, list):
        print("Error: Input must be a list.")
        return None
    index = 0
    while index < len(lst):
        if isinstance(lst[index], (int, float)):
            if lst[index] < 0:
                return lst[index]
        index += 1
    return "No negatives"

if __name__ == "__main__":
    # Task 2
    my_list_1 = [3, 5, -1, 7, -2, 8]
    print("Case1")
    print(f"My List: {my_list_1}")
    print(f"The first Negative Number in my list: {find_first_negative(my_list_1)}")
    my_list_2 =  [2, 10, 7, 0]
    print("\nCase2")
    print(f"My List: {my_list_2}")
    print(f"The first Negative Number in my list: {find_first_negative(my_list_2)}")