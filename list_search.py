""" Searching for elements in a list """

my_list = [10,20,30,40,50,60,70,80,90]

target_value = 50

if target_value in my_list:
    print(f"{target_value} is present in the list.")
else:
    print(f"{target_value} is not present in the list.")
    

# Linear search implementation
def linear_search(param_list, target):
    for index, value in enumerate(param_list):
        if value == target:
            return index  # Return the index of the target value
    return -1    

print(linear_search(my_list, target_value))  # Output: 4 (index of 50 in the list)

# end-of-file marker
        