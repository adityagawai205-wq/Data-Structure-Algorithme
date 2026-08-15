# Questions 16
arr = [1, 2, 3, 4, 5, 2, 3, 6, 7, 8, 1]
dublicate = []
copy_arr = []

for i in range(len(arr)):
  if arr[i] in dublicate:
    dub = True
    if arr[i] not in copy_arr:
      copy_arr.append(arr[i])

  dublicate.append(arr[i])

print(f"These are dublicate in Array {copy_arr}")