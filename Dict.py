a="apple"
b={}
for i in a:
    if i in b:
        b[i]+=1
    else:
        b[i]=1
print(b)
c=2
for key,value in b.items():
    if value<c:
        b=key
        c=value
    else:
        b[i]=1
print(b,c)




