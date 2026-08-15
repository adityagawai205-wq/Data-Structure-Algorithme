#Questions 17
arr = [1, 2, 3, 4, 5, 1, 2, 3, 6, 7, 8, 9]
copy_arr = []

for i in range(len(arr)):
  if arr[i] not in copy_arr:
    copy_arr.append(arr[i])

print(copy_arr)