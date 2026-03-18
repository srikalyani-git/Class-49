file = open("codingal.txt")
print(file.read())
file.close()

file = open("codingal.txt","r")
print("\n Read in parts \n")
print(file.read(8))
file.close()

file = open("codingal.txt", "a")
file.write("\n Hi I'm bhavishya and I'm 14 years old.")
file.close()