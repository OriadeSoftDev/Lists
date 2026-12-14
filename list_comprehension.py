""" This module contains functions for working with lists and strings. """

new_list = [new_item*2 for new_item in range(1, 6)]

print(new_list)  # Output: [2, 4, 6, 8, 10] 

PROGRAMMING_LANGUAGE="Python"

language_letters = [letter for letter in PROGRAMMING_LANGUAGE]

print(language_letters)  # Output: ['P', 'y', 't', 'h', 'o', 'n']

number_list = [-1, 18, -20, 2,-98,60,45,28]
square_of_negative_numbers = [number**2 for number in number_list if number < 0]
print([number**2 for number in number_list if (number % 2) is 0])

print(square_of_negative_numbers)  # Output: [1, 400, 9604]

SENTENCE: str = "My name is Dhikrullah"

consonants = [letter.lower() for letter in SENTENCE if letter not in ('a','e','i','o','u') and letter.isalpha()]

print(f"{consonants} has {len(consonants)} items.")