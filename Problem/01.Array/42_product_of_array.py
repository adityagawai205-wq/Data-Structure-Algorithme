arr = [1,2,3,4]
product = []
num = 0

for i in range(len(arr)):
  for j in range(i + 1, len(arr)):
    num += arr[i] * arr[j]

  product.append(num)

print(product)