arr = [3,2,7,4,6,1,8]

def bubble_sort(array):
    n = len(array)

    for i in range(n):
        isSwap = False
        for j in range(n-i-1):
            if array[j] > array[j+1]:
                #Swap
                # array[j], array[j+1] = array[j+1], array[j]
                temp = array[j]
                array[j] = array[j+1]
                array[j+1] = array[j]
                isSwap = True

        if not isSwap:
            break

    return array

print(bubble_sort(arr))