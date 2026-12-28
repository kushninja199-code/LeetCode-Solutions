nums=[2,3,5,8,4,1,2,4,6,8]
frequency={}
for i in range(0,len(nums)):   # O(n)
    if nums[i] in frequency:    # --
        frequency[nums[i]]+=1   #  |
    else:                       #  |O(1)
        frequency[nums[i]]=1    #  |
print(frequency)                # --
# so over all time complexity is O(n)

# or

frequecy_2={}
for i in range(0,len(nums)):
    frequecy_2[nums[i]]=frequecy_2.get(nums[i],0)+1
print(frequecy_2)  