import functools 
import itertools
n = [1,2,3,4]

res = functools.reduce(lambda x,y: x*y, n)
# it returns a calculated result
print(res)

#  Syntax = functools.reduce(function, iterable, [initializer])
# 1. it takes 2 arguments and returns a single value
# 2. the iterable is the sequence to be reduced. such as list or tuple but not set
# 3. the optional initializer provides a starting value before the first element is processed  

# sample-2 : sum it
nums = [2,4,6,8]
res2 = functools.reduce(lambda result, current: result + current, nums)
print('sample-2 response',res2)

# sample-3 find the largest number
a = [5, 9, 3, 12, 7]
res3 = functools.reduce(lambda result, current: result if result>current else current, a)
print(res3)

# accumulate
b = [2,4,6,8]
res4 = list(itertools.accumulate(b, lambda x,y: x+y))
# print(list(res4))
print(res4)
