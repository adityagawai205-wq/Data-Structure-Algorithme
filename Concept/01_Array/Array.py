
from array import *

val = array('i',[2,3,4,5,6,7])

for i in range(len(val)):
  print(val[i], end=" ")

print("\n")

for x in val:
  print(x, end=", ")

val.reverse()

for x in val:
  print(x, end=",")

print("\n")

val.insert(1,50)
val.append(100)
val[2] = 200

for x in val:
  print(x, end=",")

print("\n")
print("=============================")
val = array('i',[1,2,3,4,5,6,7,8,9])

copy_array = array(val.typecode,(x*2 for x in val))

# copy_array.pop(3)
# copy_array.remove(16)

new_array = val[::-1]

for x in new_array:
  print(x, end=",")

print("\n")

new_arr = array('i',[])

n = int(input("Enter how many elements you want to insert: "))

for i in range(1,n):
  num = int(input(f"enter elements {i}: "))
  new_arr.append(num)

for x in new_arr:
  print(x, end=",")