# Question 26

arr = [4, 5, 1, 2, 1, 4, 5]
non_repeating = 0
arr = [4, 5, 1, 2, 1, 4, 5]

for x in arr:
  if arr.count(x) == 1:
    non_repeating = x

print(non_repeating)