num=[1,-3,6,9,4,7,-4]
n=len(num)
# s=num[n-1]
# i=n-2
# while i>=0:
#     num[i+1]=num[i]
#     i-=1
# num[0]=s
# print(num)

# or

# num[:]=[num[-1]]+num[0:n-1]
# print(num)

# or

s=num[n-1]
for i in range(n-2,-1,-1):
    num[i+1]=num[i]
num[0]=s
print(num)