file1 = open("codingal.txt","r")
file2 = open("text.txt","w")

for x in file1.readlines():
    if not (x.startswith("Coding")):
        print(x)
        file2.write(x)

file1.close()
file2.close()
        
