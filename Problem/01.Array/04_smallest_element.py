##question 4
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
smallest = arr[0]

for x in arr:
  if (smallest > x):
    smallest = x

print(f"the smallest is {smallest}")