arr = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

sub_arr = []
min_sum = arr[0]

for i in range(len(arr)):
    for j in range(i, len(arr)):
        current_sum = sum(arr[i:j + 1])
        if current_sum < min_sum:
            min_sum = current_sum
            sub_arr = arr[i:j + 1]

print("Minimum sum of a contiguous subarray is:", min_sum)
        