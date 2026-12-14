""" List Insertion """ 

number_list = [1,2,3,4,5,6,7]

print(number_list)

number_list.insert(3, 10)

print(number_list)  # Output: [1, 2, 3, 10, 4, 5, 6, 7]

number_list.append(37)

print(number_list)  # Output: [1, 2, 3, 10, 4, 5, 6, 7, 37]

number_list.extend([8, 9, 10, 11,17])

print(number_list)  # Output: [1, 2, 3, 10, 4, 5, 6, 7, 37, 8, 9, 10, 11, 17]

