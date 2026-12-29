# Function = A function is a reusable block of code designed to perform a specific task

def zami(name): 
    print("This is zami", name)

zami("nawmi")

#*
# Here name is a parameter and nawmi is a argument 
#  Argument = the value passed to the function
#  Parameter = the value function received and will use in its body and it is dynamic 
#*

def student(name='nawmi', age=10):
    print(name, age)

# positional argument = values are assigned to parameters according to their position
student("Zami", 18)

# keyword arguments = explicitly give value to each argument by parameter name while calling a function
student(age=26, name='zami')

#default argument
# arbitrary positional arguments
# arbitrary keyword arguments

count = 0
def str():
    global count
    count += 1
    print(count)
str()