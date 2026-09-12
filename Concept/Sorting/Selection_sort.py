arr = [64, 25, 12, 22, 11, 90, 34, 7, 53, 18]

def Selection_sort(nums):
    n = len(nums)

    for i in range(n):
        mn = nums[i]
        ind = i
        for j in range(i + 1, n):
            if nums[j]<mn:
                mn = nums[j]
                ind = j

        nums[i],nums[ind] = nums[ind],nums[i]

    return nums

print(Selection_sort(arr))
