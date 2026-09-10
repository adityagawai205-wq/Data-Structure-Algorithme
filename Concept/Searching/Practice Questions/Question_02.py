arr = [10, 20, 30, 40, 50, 60, 70]

def binary_search(array, target):

    left, right = 0, len(array) - 1

    while left <= right:

        mid = (left + right) // 2

        if(array[mid] == target):
            return True

        elif(array[mid] < target):
            left = mid + 1

        else:
            right = mid - 1

    return "Not found!!"

print(binary_search(arr, 100))