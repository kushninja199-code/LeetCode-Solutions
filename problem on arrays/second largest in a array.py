num=[8,45,5678,-9,-98,45]
# largest=float("-inf")  # -infinity
# n=len(num)
# for i in range(0,n):
#     largest=max(largest,num[i])
# for j in range(0,n):
#     if num[j]<largest:
#         l=float("-inf")
#         l=max(l,num[j])
# print(l)

# or

largest=float("-inf")
s_largest=float("-inf")
n=len(num)
for i in range(0,n):
    if num[i]>largest:
        s_largest=largest
        largest=num[i]
    elif num[i]>s_largest and num[i]!=largest:
        s_largest=num[i]
print(s_largest)