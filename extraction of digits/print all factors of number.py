num=20
a=1
for i in range(1,num//2+1): # as there is no factor between num and num//2
    if num%i==0:
        a+=1
    else:
        continue
print(a)
# time complexitity=O(N/2) it is almost equal to O(N).

# or

from math import sqrt
a=0
for i in range(1,int(sqrt(num))+1):
    if num%i==0:
        a+=1
        if num//i!=i:
            a+=1
print(a)
# time complexitity=O(N^(1/2))
