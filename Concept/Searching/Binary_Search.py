arr = [1,2,3,4,5,6,7,8,9,10,13,14,15,16,17,18,90,111,234,567,890]

def binary(array, target):
    left , right = 0, len(array) - 1

    while left <= right:

        mid = (left + right) // 2

        if array[mid] == target:
            return f"index of {target} is {mid}"

        elif array[mid] < target:

            left  = mid + 1

        else:

            right = mid - 1

print(binary(arr, 10 ))