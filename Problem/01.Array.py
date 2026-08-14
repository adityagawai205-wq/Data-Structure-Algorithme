import numpy as np
 
# ##question 1
# arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]
# print(arr)
#
# ##question 2
# count = 0

# for x in arr:
#   print(x, end=",")
#   count += 1

# print(f"The Length of array is {count}")

# ##question 3
# largest = arr[0]

# for x in arr:
#   if (largest < x):
#     largest = x

# print(f"The largest elements is {largest}")

# ##question 4
# smallest = arr[0]

# for x in arr:
#   if (smallest > x):
#     smallest = x

# print(f"the smallest is {smallest}")

# ##Question 5
# sum = 0

# for x in arr:
#   sum += x

# print(f"the sum of all elements is {sum}")

# ##question 6
# sum = 0

# for x in arr:
#   sum += x

# avg = int(sum / len(arr))
# print(f"the avgrange is {avg}")

# ##question 7
# even = 0

# for x in arr:
#   if ( x % 2 == 0):
#     even += 1

# print(f"There are {even} even number in the array")

# #question 8
# odd = 0
# for x in arr:
#   if ( x % 2 != 0):
#     odd += 1

# print(f"there are {odd} Odd number in the array")

# ## Question 9

# positive = 0
# negative = 0
# zero = 0

# for x in arr:
#   if x == 0:
#     zero += 1
#   elif x > 0:
#     positive += 1
#   else:
#     negative += 1

# # print(f"There are {zero} zero's, {positive} positive no's and {negative} negative no's")

# ## questions 10
# num = 6
# index = 0
# for i in range(len(arr)):
#   if ( arr[i] == num ):
#     index = i
#     break

# print(f"The index of {num} is {index}")

## Question 11
# left = 0
# right = len(arr) -1

# while left < right:
#   arr[left],arr[right] = arr[right],arr[left]

#   left += 1
#   right -= 1

# print(arr)



## Question 12
# sort = False
# for i in range(len(arr)-1):
#   if arr[i] > arr[i+1]:
#     sort = True
#     break  

# if sort:
#   print("Array is unsorted")
# else:
#   print("Array is sorted")

## Question 13

# largest = arr[0]
# second_largest = arr[1]

# for x in arr:
#   if x > largest:
#     second_largest = largest
#     largest = x
    

# print(f"The second largest number is {second_largest}")

## Question 14
# smallest = arr[0]
# second_smallest = arr[1]

# for x in arr:
#   if x < smallest:
#     second_smallest = smallest
#     smallest = x

# print(f"the second smallest number is {second_smallest}")

# Question 15
# count = 0
# num = int(input("Enter a number to find how many time in a array:  "))
# found = False

# for x in arr:
#   if num not in arr:
#     print("there is no such number in Array")
#     break

#   if num == x:
#     found = True
#     count += 1

# if found: print(f"the number comes in array {count}")

##Questions 16
# dublicate = []
# copy_arr = []

# for i in range(len(arr)):
#   if arr[i] in dublicate:
#     dub = True
#     if arr[i] not in copy_arr:
#       copy_arr.append(arr[i])

#   dublicate.append(arr[i])

# print(f"These are dublicate in Array {copy_arr}")

##Questions 17

# copy_arr = []

# for i in range(len(arr)):
#   if arr[i] not in copy_arr:
#     copy_arr.append(arr[i])

# print(copy_arr)

## Question 18
# num = int(input("Enter a number to find all number greater than: "))
# greater = []
# found = False
# for x in arr:

#       if (x > num not in arr) and (num in arr):
#         print("This is the largest number in Array")
#         break

#       if (x > num) :
#                     found = True
#                     greater.append(x)

    
# if found: print(f"These are the number {greater} greater than {num}")

##Questions 19
# num = int(input("Enter a number to find all number smaller than: "))
# smaller = []
# found = False

# for x in arr:
#   if (x < num not in arr) and (num in arr):
#     print("This is smallest number in array")
#     break

#   if (x < num):
#     found = True
#     if x not in smaller:
#       smaller.append(x)

# if found: print(f"These are the number {smaller} smaller than {num}")
# else: print("this is smallest number in array")

## Question 20
# largest = arr[0]
# smallest = arr[0]

# for x in arr:
#   if (largest < x):
#     largest = x

# for x in arr:
#   if (smallest > x):
#     smallest = x

# difference = largest - smallest
# print(difference)

## question 21
# zero = []
# arr = [0,1,2,4,5,0,2,0,9]
# for x in arr:
#   if x == 0:
#     zero.append(x)
#     arr.remove(x)

# arr.extend(zero)
# print(arr)

#questions 22
# negative = [ ]
# positive = [ ]

# arr = [ -5,-3,-2,-1,0,1,2,3,4,5]
# for x in arr:
#   if x < 0:
#     negative.append(x)

# for x in arr:
#   if x not in  negative:
#     positive.append(x)

# negative.extend(positive)
# print(negative)

#question 23
# even = []
# remaining = []

# arr = [1,2,3,4,5,6,7,8,9,10]

# for x in arr:
#   if (x % 2 == 0):
#     even.append(x)

# for x in arr:
#   if (x not in even):
#     remaining.append(x)

# even.extend(remaining)
# print(even)

#question 24
# missin_vlaue = 0
# found = False
# arr = [1,2,3,4,5,6,8]

# for x in range(1,len(arr)+1):
#   if (x not in arr):
#     found = True
#     missin_vlaue = x
#     break

# print(f"missing vlaue is {missin_vlaue}") if found else print("There no missing vlaue")

#question 25
# repeat = []
# arr = [1,2,3,4,2,5,3,6]

# for x in arr:
#   if x in repeat:
#     print(x)
#     break

#   repeat.append(x)

#Question 26

# non_repeating = 0
# arr = [4, 5, 1, 2, 1, 4, 5]

# for x in arr:
#   if arr.count(x) == 1:
#     non_repeating = x

# print(non_repeating)

#questioin 27
# insterscation = []
# A = [1, 2, 3, 4]
# B = [3, 4, 5, 6]

# for x in A:
#   if x in B:
#     insterscation.append(x) 

# print(f"These are the commong element in A&B {insterscation}")

#question 28
# union = []
# A = [1, 2, 3, 4]
# B = [3, 4, 5, 6]

# for x in A:
#   union.append(x)

# for x in B:
#   if x not in union:
#     union.append(x)

# print(union)

#Question 29
# common = []
# A = [1, 2, 3, 4, 5, 6]
# B = [2, 4, 6, 8, 10]
# C = [0, 2, 4, 6, 12]

# for x in A:
#   if x in B and x in C:
#     common.append(x)

# print(common)

#question 30

# arr = [2, 3, 5, 3, 2]

# for x in arr:
#   if arr.count(x) == 1:
#     print(x)
#     break


#question 31
# arr = [1, 2, 3, 4, 5]

# left = 0
# right = len(arr) -1

# while left < 1:
#   arr[left],arr[right] = arr[right],arr[left]

#   left += 1
#   right -= 1

# print(arr)

#question 32
# arr = [1,2,3,4,5]
# k = 2
# last = []
# remaining = []


# last =arr[-k:]
# remaining = arr[:-k]
# arr = last + remaining
# print(arr)

#question 33
arr = [8, 3, 6, 2, 10, 4, 12, 1, 9]
smallest = arr[0]
max_difference = 0
difference = 0

for i in range(len(arr)):
  if arr[i] < smallest:
    smallest = arr[i]
    
  if smallest < arr[i]:
    difference = arr[i] - smallest

  if difference > max_difference:
    max_difference = difference


print(max_difference)


















  

    
        
        
  






