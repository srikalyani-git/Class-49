file1 = open("codingal.txt","r")
file2 = open("text.txt","w")
i = 0
for x in file1.readlines():
    i += 1
    if i%2 != 0:
        print(x)
        file2.write(x)

file1.close()
file2.close()