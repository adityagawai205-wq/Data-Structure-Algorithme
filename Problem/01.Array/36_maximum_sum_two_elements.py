arr = [1,4,26,7,2,4,8,78]

largest = arr[0]
second_largest = arr[1]
max_sum = 0
for i in arr:
  if i > largest:
    second_largest = largest
    largest = i
    max_sum = largest + second_largest

print(f"The maximum sum of two elements in the array is: {max_sum}")