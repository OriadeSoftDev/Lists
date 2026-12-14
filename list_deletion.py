""" Deleting elements from a list """

# Slicing a list to remove elements

letters_list = ['a', 'b', 'c', 'd', 'e', 'f']

print(letters_list[1:-7])  # Output: ['b', 'c', 'd']

# Popping an element in a list
letters_list.pop(2)  # Removes the element at index 2 ('c')
print(letters_list)  # Output: ['a', 'b', 'd', 'e', 'f']

del letters_list[-3:-1] # Deletes the element at index 1 ('b')

print(letters_list)  # Output: ['a', 'd', 'e', 'f'] 