# From a list [1, 2, 3, 4, 5], create a list where:
# even numbers remain the same
# odd numbers are replaced with "odd"
nums = [1, 2, 3, 4, 5]
result = [x if x % 2 == 0 else "odd" for x in nums]
print(result)