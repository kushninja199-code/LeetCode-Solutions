num=[1,1,1,5,6,6,7,7,7,9,9,10]
# remove duplicate
output={}
n=len(num)
for i in range(0,n):
    if num[i] not in output:
        output[num[i]]=0
j=0
for k in output:
    num[j]=k
    j+=1
print(num)

# or

# n=len(num)
# if n==1:
#     print(1)
# i=0
# j=i+1
# while j<n:
#     if num[j]!=num[i]:
#         i+=1
#         num[i],num[j]=num[j],num[i]
#     j+=1
# print(i+1)