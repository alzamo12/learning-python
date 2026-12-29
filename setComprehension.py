# Syntax = expression for item in iterable if condition
#  or simply = expression loop condition
# expression = the operation to each item
# iterable = the source collection
# condition = filter elements before adding them 

a = {2,2,4,4,5,5,6,6,7,7,8,9,9,10,10}
res = {x+2 for x in a if x % 2 == 0}
print(res)