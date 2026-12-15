a = 100
print("a:", a)
message = "hello world"
print(message)

# Dunder __builtins__, __init__
message = "PYTHON: Everything is object!"
print(message)

result = type(message)
print("result:", result)

''' In Python, there are builtin tools:
(1) TYPES > int float str list dict
(2) FUNCTIONS > print() len() input() type() str() int()
(3) CONSTANTS > True False None
'''

print(dir(__builtins__))

print("==================")
# in java ,variable is a name storage location
# in python,variable is named reference
count = 100
count_type = type(count)
print(f"the count: {count} and type:{count_type}")

result1 = count.bit_count()  # method
result2 = count.numerator  # state
print(result1, result2)
