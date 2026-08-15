# question 23
arr = [1,2,3,4,5,6,7,8,9,10]
even = []
remaining = []

arr = [1,2,3,4,5,6,7,8,9,10]

for x in arr:
  if (x % 2 == 0):
    even.append(x)

for x in arr:
  if (x not in even):
    remaining.append(x)

even.extend(remaining)
print(even)