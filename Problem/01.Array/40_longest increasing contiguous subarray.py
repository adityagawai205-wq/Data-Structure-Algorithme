arr = [2, 4, 6, 3, 5, 7, 9, 1, 2]

sub_arr = [arr[0]]
longest_sub_arr = [arr[0]]

for i in range(1, len(arr)):

    if arr[i] > arr[i - 1]:
        sub_arr.append(arr[i])

    else:
        if len(sub_arr) > len(longest_sub_arr):
            longest_sub_arr = sub_arr.copy()

        sub_arr = [arr[i]]


# Check the final increasing sequence
if len(sub_arr) > len(longest_sub_arr):
    longest_sub_arr = sub_arr.copy()


print(longest_sub_arr)
print(len(longest_sub_arr))