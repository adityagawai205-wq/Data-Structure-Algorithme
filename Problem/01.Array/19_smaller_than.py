#Questions 19
arr = [1, 2, 3, 4, 5, 1, 2, 3, 6, 7, 8, 9]
num = int(input("Enter a number to find all number smaller than: "))
smaller = []
found = False

for x in arr:
  if (x < num not in arr) and (num in arr):
    print("This is smallest number in array")
    break

  if (x < num):
    found = True
    if x not in smaller:
      smaller.append(x)

if found: print(f"These are the number {smaller} smaller than {num}")
else: print("this is smallest number in array")