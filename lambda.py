# Lambda functions are small anonymous functions meaning they do not have a defined name
# 1. contain only 1 expression
# 2. result of that expression is returned automatically. no return keyword needed

# sample - 1
school = 'armanitola govt. high school'

convertToUppercase = lambda word: word.upper()
print(convertToUppercase(school))

# sample - 2 : condition checking
checkNumber=lambda x: "Positive" if x > 0 else "Negative" if x<0 else "Zero"
print(checkNumber(69))
print(checkNumber(-69))
print(checkNumber(0))

# sample - 3 : list comprehension
multipliedList = [lambda arg=x: arg*10 for x in range(1,5)]
for i in multipliedList:
    print(i())

# sample - 4 : returning multiple result

calc = lambda x,y : (x+y, x*y)
res = calc(6, 9)
print(res)