# Question 12
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]

sort = False
for i in range(len(arr)-1):
  if arr[i] > arr[i+1]:
    sort = True
    break  

if sort:
  print("Array is unsorted")
else:
  print("Array is sorted")