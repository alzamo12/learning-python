# 1. first create the file before writing the contents
# we can control creation behaviour with the mode passed to open()

# *
#  mode options 
#  w = write mode; create file if missing, erases if if it exists
#  a = Append mode: create file if missing, writes data always at the end
#  x = exclusive create: creates new file but fails with FileExistsError if it already exists
#  b = Binary flag: used with other modes like "wb" "ab" for binary files
#  + = Read/Write flag: combine with other modes "r+" "w+" for both reading and writing
#  encoding = specify text encoding "utf-8" while working with text files
#  newline =  control new line translation in text mode "\n"
# * #

# here w truncates zami.txt file content and writes the fresh content
# the with keyword(block) ensures that the file is closed properly
with open("zami.txt", "w") as file:
    file.write("Zami is Learning python today\n")
    file.write("He is learning file handling in Python")

# append mode: using a mode we can add new data at the end of a file. the past the remains
with open("zami.txt", "a") as file:
    file.write("\nZami has complete write and read mode in python file handling")

try:
    with open("zami.txt", "x") as file:
        file.write("Zami is great")
except:
    print("zami.txt file already exists, exclusive creation aborted")
 


with open("zami.txt", "r") as file:
    print(file.read())


# writing multiple lines
lines = ["zami\n", "abdullah\n", "nazah"]
with open("people.txt", "w") as file:
    file.writelines(lines)
with open("people.txt", "r") as file:
    print(file.read())

newLines = ['line A', 'line B', 'Line C']
text = "\n".join(newLines)
with open("lines.txt", "w") as file:
    file.write(text)
with open("lines.txt", "r") as file:
    print(file.read())

# write a binary file
# import brevo from "./brevo.jpeg"
image = open("brevo.jpeg", "rb")
with open("file.bin", "wb") as file:
    file.write(image.read())