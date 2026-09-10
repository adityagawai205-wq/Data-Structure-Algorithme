arr = [10, 20, 30, 40, 50, 60, 70]



def binary_search(array, target):
    count = 0
    left, right = 0, len(array) - 1

    while left <= right:

        mid = (left + right) // 2
        if (array[mid] == target):
            count += 1
            return f"{target} found by {count} Comparisions" 

        elif (array[mid] < target):
            count += 1
            left = mid + 1

        else: 
            count += 1
            right = mid - 1

print(binary_search(arr, 60))