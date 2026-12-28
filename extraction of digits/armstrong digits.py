num=153
n=num
ld=num%10

a=0
while n>0:
    b=n%10    
    a=a+(b**ld) 
    n=n//10
print(a)
