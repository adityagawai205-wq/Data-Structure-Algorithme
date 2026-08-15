 # Question 9

arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]

positive = 0
negative = 0
zero = 0

for x in arr:
  if x == 0:
    zero += 1
  elif x > 0:
    positive += 1
  else:
    negative += 1

print(f"There are {zero} zero's, {positive} positive no's and {negative} negative no's")