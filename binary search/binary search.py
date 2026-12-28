nums = [2,4,6,7,9,11,18,19]
target=8
n=len(nums)
low=0
high=n-1
mid=int((high+low)/2)
while target!=nums[mid]:
    mid=int((high+low)/2)
    if nums[mid]==target and low<=high:
        print(mid)
        break
    elif high<low:
        print(mid)
        break
    elif nums[mid]>target:
        high=mid-1
    elif nums[mid]<target:
        low=mid+1
    