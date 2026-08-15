# Question 13
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]
largest = arr[0]
second_largest = arr[1]

for x in arr:
  if x > largest:
    second_largest = largest
    largest = x
    

print(f"The second largest number is {second_largest}")