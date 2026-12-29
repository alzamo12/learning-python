# * 
#  There are 3 control statements : 
#   1. break = terminates the loop
#   2. continue = skip the current iteration
#   3. pass = does nothing. useful for implementing functionality or logic later
# *


# Break statements: 

for i in range(1, 10):
    if i==5:
        break
    # print(i)


# Continue statements:

for i in range(1, 10, 2):
    if i==3:
        continue
    print(i)

# Pass
for i in range(1, 5):
    pass