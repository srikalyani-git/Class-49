file_read = open("codingal.txt","r")
print("File in Read Mode")
print(file_read.read())
file_read.close()

file_write = open("codingal.txt","w")
print("File in Write Mode")
file_write.write("Hi I'm Penguin and I'm 1 year old")
file_write.close()

file_append = open("codingal.txt","a")
print("file in append mode")
file_append.write("\n Hi I'm Bhavishya and I'm 14 years old.")
