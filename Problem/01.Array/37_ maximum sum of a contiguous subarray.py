arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]
sub_arr = []
max_sum = arr[0]

for i in range(len(arr)):
  for j in range(1, len(arr)):
    current_sum = sum(arr[i:j+1])
    if current_sum > max_sum:
      max_sum = current_sum
      sub_arr = arr[i:j+1]

print("Maximum sum of contiguous subarray: ",max_sum)