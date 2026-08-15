# question 8
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]
odd = 0
for x in arr:
  if ( x % 2 != 0):
    odd += 1

print(f"there are {odd} Odd number in the array")