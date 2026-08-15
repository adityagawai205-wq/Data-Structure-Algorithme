#  Question 15
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]
count = 0
num = int(input("Enter a number to find how many time in a array:  "))
found = False

for x in arr:
  if num not in arr:
    print("there is no such number in Array")
    break

  if num == x:
    found = True
    count += 1

if found: print(f"the number comes in array {count}")