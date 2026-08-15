# question 25
arr = [1,2,3,4,2,5,3,6]
repeat = []
arr = [1,2,3,4,2,5,3,6]

for x in arr:
  if x in repeat:
    print(x)
    break

  repeat.append(x)