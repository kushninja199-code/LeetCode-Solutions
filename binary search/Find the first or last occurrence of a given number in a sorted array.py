nums = [5,7,7,8,8,10]
target = 8
def findFirst(nums, target):
    lb = -1
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            lb = mid
            high = mid - 1
        elif nums[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return lb

def findLast(nums, target):
    ub = -1
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            ub = mid
            low = mid + 1  
        elif nums[mid] > target:
            high = mid - 1
        else:
            low = mid + 1
    return ub

print([findFirst(nums, target), findLast(nums, target)])