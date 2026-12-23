with open("input.txt","r") as file:
    data =file.readlines()
    c=[]
    for i in data:
        l=i.strip()
        if l!="" and l not in c:
            c.append(l)
print(c)