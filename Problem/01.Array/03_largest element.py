 ##question 3
arr = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
largest = arr[0]

for x in arr:
  if (largest < x):
    largest = x

print(f"The largest elements is {largest}")