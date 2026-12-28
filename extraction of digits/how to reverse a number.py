num=4556
n=num
result=0
while n>0:
    rd=n%10
    result=(result*10)+rd
    n=n//10
print(result)