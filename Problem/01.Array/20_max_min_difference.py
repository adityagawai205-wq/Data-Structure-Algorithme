# Question 20
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
largest = arr[0]
smallest = arr[0]

for x in arr:
  if (largest < x):
    largest = x

for x in arr:
  if (smallest > x):
    smallest = x

difference = largest - smallest
print(difference)