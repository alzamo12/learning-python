numbers = [10,20,30]
# print(numbers)
numbers.append(50)

# print(numbers)

numbers.insert(1,0)
# print(numbers)
# numbers.extend()

chicks = ['tasfia', 'tanha']

chicks.extend(['jannat', 'sabikin'])
print(chicks)
chicks.remove("tasfia")
print(chicks)
chicks.pop()
print(chicks)
# chicks.sort()
# print("sorted chicks", chicks)

quiz = [44, 55, 77, 33, 89, 65]
quiz.sort()
print(quiz)

friends = ['ismail', 'mashruf', 'masum', 'motabhai']
friends.sort(reverse=True)
print(friends)

testIndex=friends.index('ismail', 1, 4)
print(testIndex)
# print(friends.mas)

countIsmail = friends.count("ismail")
print(countIsmail)

chicks.clear()
print(chicks)