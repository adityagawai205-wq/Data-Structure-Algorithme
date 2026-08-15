
# question 21
arr = [0,1,2,4,5,0,2,0,9]
zero = []
arr = [0,1,2,4,5,0,2,0,9]
for x in arr:
  if x == 0:
    zero.append(x)
    arr.remove(x)

arr.extend(zero)
print(arr)