# 1.opening a file
f = open("geek.txt", 'r')
# print(f, type(f))

print("file name:", f.name)
print("file mode:", f.mode)
print("is closed?", f.closed)


# 2. closing a file
f.close()
print("is closed?", f.closed)
# print(f)

# 3. reading a file
file = open("geek.txt", "r")
fileContent = file.read()
print(fileContent)
file.close()

# use with statement that auto closes the file after reading
with open("geek.txt", "r") as file2:
    content = file2.read()
    print("with statement printing:", content)

# line by line reading
file2 = open("geek.txt", 'r')
for line in file2:
    print(line.strip())
# use readline
file2.seek(0)
line = file2.readline()
while line:
    print('readline',line.strip())
    line = file2.readline()
file2.close()

#  use binary file

# binaryFile = open("brevo.jpeg", 'rb')
# content=binaryFile.read()
# print(content)
# binaryFile.close()

with open("brevo.jpeg", 'rb') as f:
    data = f.read(64)
    print(data.hex(" "))