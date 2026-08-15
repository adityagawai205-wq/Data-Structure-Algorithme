# Question 11
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]
left = 0
right = len(arr) -1

while left < right:
  arr[left],arr[right] = arr[right],arr[left]

  left += 1
  right -= 1

print(arr)