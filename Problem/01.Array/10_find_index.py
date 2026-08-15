 # questions 10
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]

num = 6
index = 0
for i in range(len(arr)):
  if ( arr[i] == num ):
    index = i
    break

print(f"The index of {num} is {index}")