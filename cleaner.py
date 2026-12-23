with open("input.txt","r") as file:
    data =file.readlines()
    c=[]
    print("Before cleaning:")
    print("".join(data))
    for i in data:
        l=i.strip()
        if l!="" and l not in c:
            c.append(l)
with open("output.txt","w") as file:
    for i in c:
        file.write(i+"\n")
print("\nAfter cleaning:")
print("\n".join(c))
print("\nData has been cleaned and written to output.txt")