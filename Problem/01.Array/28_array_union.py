# question 28
union = []
A = [1, 2, 3, 4]
B = [3, 4, 5, 6]

for x in A:
  union.append(x)

for x in B:
  if x not in union:
    union.append(x)

print(union)