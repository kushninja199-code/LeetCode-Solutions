nums = [1,1,1,1,2,2,3,3,3,4,4,4,5,5]
target = 8
# l = set()
# for i in range(len(nums)):
#     for j in range(i+1,len(nums)):
#         for k in range(j+1,len(nums)):
#             # myset=set()
#             a=target-(nums[i]+nums[j]+nums[k])
#             if a in nums[k+1:len(nums)]:
#                 temp=[nums[i],nums[j],nums[k],a]
#                 temp.sort()
#                 l.add(tuple(temp))
#                 # myset.add(nums[j])
# print([list(ans) for ans in l])

# optimal solution
n=len(nums)
nums.sort()
ans=[]
for i in range(0,n):
    if i>0 and nums[i]==nums[i-1]:
        continue
    for j in  range(i+1,n):
        if j>i+1 and nums[j]==nums[j-1]:
            continue
        k=j+1
        l=n-1
        while k<l:
            if nums[i]+nums[j]+nums[k]+nums[l]==target:
                ans.append([nums[i],nums[j],nums[k],nums[l]])
                k+=1
                l-=1
                while k<l and nums[k]==nums[k-1]:
                    k+=1
                while k<l and nums[1]==nums[l+1]:
                    l-=1
            elif nums[i]+nums[j]+nums[k]+nums[l]<target:
                k+=1
            else:
                l-=1
print(ans)
                