"""Operations on lists """
    
a = [1, 2, 3, 4, 5]
b = [6, 7, 8, 9, 10]

c=a+b
 
print(c)  # Output: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

a = [0]
a *= 4

print(a)  # Output: [0, 0, 0, 0]

print(len(a))  # Output: 4

print(max(c))  # Output: 10

print(min(b))# Output: 6

print(sum(c))  # Output: 55
  