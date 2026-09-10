arr = [10, 20, 30, 40, 50, 60, 70]

def binary_search(array, target):

    left, right = 0, len(array) - 1

    while left <= right:

        mid = (left + right) // 2
        print(f"Mid = {mid}, Left = {left} right = {right}")
        if (array[mid] == target):
            return f"{target} found on {(mid)} index" 

        elif (array[mid] < target):

            left = mid + 1

        else: 

            right = mid - 1

print(binary_search(arr, 60))