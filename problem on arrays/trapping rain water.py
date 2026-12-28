height = [4,2,3]
# this code is not completely correct
water=0
i=0
for j in range(i+1,len(height)):
    if height[j]>=height[i]:
        i=j
    else:
        for k in range(i+1,len(height)):
            a=0
            if height[i]<=height[k]:
                a=1
                break
            
        if a==1:
            water+=(height[i]-height[j])
        else:
            i+=1
print(water)