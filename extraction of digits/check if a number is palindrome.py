num=6556
n=num
result=0
while n>0:
    rd=n%10
    result=(result*10)+rd
    n=n//10
if result==num:
    print(True)
else:
    print(False)
# time complexity of this is O(log10(N))    