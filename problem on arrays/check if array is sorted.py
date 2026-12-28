num=[1, 2, 3, 4, 5, 6, 7, 8, 9]
n=len(num)
count=0
for i in range(0,n-1):
    if num[i]<num[i+1]:
        continue
    else:
        print(False)
        count=1
if count==0:
    print(True)