#question 24
arr = [1,2,3,4,5,6,8]
missin_vlaue = 0
found = False
arr = [1,2,3,4,5,6,8]

for x in range(1,len(arr)+1):
  if (x not in arr):
    found = True
    missin_vlaue = x
    break

print(f"missing vlaue is {missin_vlaue}") if found else print("There no missing vlaue")