list=[0,7,5,4,0,4]
for i in range(0,len(list)):
    if list[i]==0:
        list.remove(list[i])
        list.append(0)
print(list)


# optimum solution:
a=0
list=[0,7,5,4,0,4]
for num in list:
    if num!=0:
        list[a]=num
        a+=1
for j in range(a,len(list)):
    list[j]=0