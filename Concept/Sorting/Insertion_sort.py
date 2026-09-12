arr = [64, 25, 12, 22, 11, 90, 34, 7, 53, 18]

def Insertion_sort(array):
    n = len(array)

    for i in range(1,n):
        key = array[i]
        j = i-1

        while j>= 0 and array[j] > key:
            array[j+1] = array[j]
            j -= 1

        array[j+1] = key
    return array

print(Insertion_sort(arr))