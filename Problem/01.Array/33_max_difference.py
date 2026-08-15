#question 33
arr = [8, 3, 6, 2, 10, 4, 12, 1, 9]
smallest = arr[0]
max_difference = 0
difference = 0

for i in range(len(arr)):
  if arr[i] < smallest:
    smallest = arr[i]
    
  if smallest < arr[i]:
    difference = arr[i] - smallest

  if difference > max_difference:
    max_difference = difference


print(max_difference)