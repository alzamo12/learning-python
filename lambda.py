# Lambda functions are small anonymous functions meaning they do not have a defined name
# 1. contain only 1 expression
# 2. result of that expression is returned automatically. no return keyword needed

# sample - 1
school = 'armanitola govt. high school'

convertToUppercase = lambda x: school.upper()
print(convertToUppercase(school))