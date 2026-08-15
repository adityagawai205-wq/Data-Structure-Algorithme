# questions 22
arr = [ -5,-3,-2,-1,0,1,2,3,4,5]
negative = [ ]
positive = [ ]

arr = [ -5,-3,-2,-1,0,1,2,3,4,5]
for x in arr:
  if x < 0:
    negative.append(x)

for x in arr:
  if x not in  negative:
    positive.append(x)

negative.extend(positive)
print(negative)
