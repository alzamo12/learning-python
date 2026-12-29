# Map = applies function to every element of an iterable and returns a map object containing the transformed values
#  Syntax = map(function, iterable)

# sample-1: double each element of a list and then convert it to list

def double(x):
    return x*2

numbers = [1, 2, 3, 4]
res = map(double, numbers)
print(list(res))

# 1. map applies double(x) to each element of the list
# 2. Each value is multiplied by 2
#  list(res) converts the map object to list

# sample-2: map with lambda
marks = [30, 33, 40, 10]
res2 = map(lambda x: x*x, marks)
print(list(res2))

# sample-3: map with multiple iterables
a = [1,2,3]
b = [4,5,6]

res3 = map(lambda x,y: x+y, a, b)
print(list(res3))

# sample-4: using maps with tuples
nums = (1,2,3,4)
res4 = tuple(map(lambda x: x+10, nums))
print(res4)