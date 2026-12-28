num=345346
n=num
count=0
while n>0:
    n=n//10
    count+=1
print(count)

# or 

# import math
# print(int(math.log10(n)+1))