num=[8,45,5678,-9,-98,45]
largest=float("-inf")  # -infinity
n=len(num)
for i in range(0,n):
    largest=max(largest,num[i])
print(largest)