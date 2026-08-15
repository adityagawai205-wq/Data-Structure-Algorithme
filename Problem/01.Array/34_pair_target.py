arr = [4, 8, 3, 10, 6, 2]
target = 12

for i in range(len(arr)):
  for j in range(i + 1,len(arr)):
    if (arr[i] + arr[j] == target):
      print(f"The two number are: {arr[i]} and {arr[j]}")
      break
  break
      
  