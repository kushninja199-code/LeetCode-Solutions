a = [1, 2, 3, 4, 5]
b = [1, 2, 3, 6, 7]
c=[]
n=len(a)
m=len(b)
i=0
j=0
while i<n and j<m:
    if a[i]<=b[j]:
        if len(c)==0 or c[-1]!=a[i]:
            c.append(a[i])
        i+=1
    else:
        if len(c)==0 or c[-1]!=b[j]:
            c.append(b[j])
        j+=1
while i<n:
    if len(c)==0 or c[-1]!=a[i]:
        c.append(a[i])
    i+=1
while j<m:
    if len(c)==0 or c[-1]!=b[j]:
        c.append(b[j])
    j+=1
print(c)