s = "(()())(())"
for i in range(0,len(s)-1):
    if s[i]=="(" and s[i+1]!=")":
        s.replace(s[i],"")
    elif s[i]==")" and s[i+1]!="(":
        s.replace(s[i+1],"")
print(s)