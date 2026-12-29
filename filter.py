def isEven(num):
    return num % 2 == 0

nums = [2,4,6,8,11,13,15]
res = list(filter(isEven, nums))
print(res)
