# Question 14
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]

smallest = arr[0]
second_smallest = arr[1]

for x in arr:
  if x < smallest:
    second_smallest = smallest
    smallest = x

print(f"the second smallest number is {second_smallest}")