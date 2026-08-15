# Question 29
common = []
A = [1, 2, 3, 4, 5, 6]
B = [2, 4, 6, 8, 10]
C = [0, 2, 4, 6, 12]

for x in A:
  if x in B and x in C:
    common.append(x)

print(common)