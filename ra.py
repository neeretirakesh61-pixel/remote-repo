numbers = [1, 4, 5, 6, 7, 8, 9, 10]

# Filter even numbers using list comprehension
even_numbers = [num for num in numbers if num % 2 == 0]

print(f"Original list: {numbers}")
print(f"Even numbers: {even_numbers}")