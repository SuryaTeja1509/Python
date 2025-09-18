s=open("notes.txt",mode="r")
print(s.read())
print(s.read(1))
for i in s:
    print(i\n)
s.close()