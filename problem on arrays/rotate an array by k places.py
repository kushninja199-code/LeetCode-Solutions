num=[1,-3,6,9,4,7]
k=3
n=len(num)
# remainder=k%n
# for _ in range(0,remainder): # if you just want a loop then put _. you can also use i but it is a technique to show that it is not used in the code .
#     e=num.pop()
#     num.insert(0,e)
# print(num)

# or

# k=k%n
# num[:]=num[n-k:]+num[0:n-k]
# print(num)

# or

def reverse(num,left,right):
    while right>left:
        num[left],num[right]=num[right],num[left]
        left+=1
        right-=1
k=k%n
reverse(num,n-k,n-1)
reverse(num,0,n-k-1)
reverse(num,0,n-1)
print(num)