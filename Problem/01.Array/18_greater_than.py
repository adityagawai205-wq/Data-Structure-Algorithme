# Question 18
arr = [1,1,2,2,2,3,3,4,5,6,7,8,8,9,10,9,10,12]
num = int(input("Enter a number to find all number greater than: "))
greater = []
found = False
for x in arr:

      if (x > num not in arr) and (num in arr):
        print("This is the largest number in Array")
        break

      if (x > num) :
                    found = True
                    greater.append(x)

    
if found: print(f"These are the number {greater} greater than {num}")