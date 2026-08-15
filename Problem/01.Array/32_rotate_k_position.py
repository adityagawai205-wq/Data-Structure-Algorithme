# question 32
arr = [1,2,3,4,5]
k = 2
last = []
remaining = []


last =arr[-k:]
remaining = arr[:-k]
arr = last + remaining
print(arr)