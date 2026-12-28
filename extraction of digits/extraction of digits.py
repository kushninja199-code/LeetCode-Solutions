n=3456
# print the last digit.
print(n%10)
# print the 3rd digit of n.
print((n//10)%10)
# and print the digits you want like for 2nd digit do floor division with 10.

num=3496
# print its digits in one line. (from once to thousand)
while num>0:
    digit=num%10
    print(digit,end=" ")
    num=num//10