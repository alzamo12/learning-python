# list loop

#*
#  for loop:
#   1. Iterates over a sequence
#   2. useful for collections
#   3. often used when iterations are known
#*

students = ['zami', 'ibrahim', 'ismail']

for student in students:
    print(student)

# while loop

#*
#  While Loop
#   1. Runs while a condition is true 
#   2. Useful for condition based operations
#   3. Often used when iterations are known
# *

count = 0

while count <=5:
    print(count)
    count += 1


# this programme continuously asks for password till it is correct
password = ''

while password != 'zami' :
    password = input("Enter password: ")

print("password successful")