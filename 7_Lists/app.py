letters = ["a", "b", "c", "d"]

number = [[0, 1], [2, 3], [4, 5]]

# Use * to repeat items in a list
zeros = [0] * 10
print(zeros)

# Use + to concatenate multiple lists
combined = zeros + letters
print(combined)

# list() built in function
numbers = list(range(20))
print(numbers)

char = list("Hello world!")
print(char)


# Use len() to determine the length of a list
print(len(char))


# Accessing Elements In A List
names = ["joe", "Kofi", "ben", "sarah"]

# use sqaure brackets to access elements
print(names[0])

names[0] = "godsway"
print(names)

# negative index starts from the end of the list backwards
print(names[-1])


# slicing a list
print(names[0:2])

print(names[0:])

print(names[:3])

print(names[:])


# Using Steps
numbers = list(range(20))

print(numbers[::2])

print(numbers[::3])

print(numbers[::-1])

print(numbers[::-2])


# List Unpacking
numbers = [1, 2, 3, 4, 4, 4, 7]

first, second, *others, last = numbers

print(first)
print(second)
print(others)
print(last)


# Looping Over List
letters = ["a", "b", "c"]

for Letter in enumerate(letters):
    index, letter = Letter

    print(index, letter)

# Adding and removing items
letters = ["a", "b", "c"]

# add to the end of a list
letters.append("d")
print(letters)

# add an item at a specified position
letters.insert(0, "x")
letters.insert(2, "x")
print(letters)



# remove items
letters.pop()
print(letters)

letters.remove("b")
print(letters)

del letters[0:2]
print(letters)

letters.clear()
print(letters)



#Finding Elements
letters = ["a", "b", "c"]

if "b" in letters:
    print(letters.index("b"))

print(letters.count("d"))


# Sorting Items
numbers = [2, 74, 7, 5, 95]

# ascending
numbers.sort()

# descending
numbers.sort(reverse=True)

# using the sorted() function
print(sorted(numbers))


# Lambda functions
items = [
    ("product1", 6),
    ("product3", 23),
    ("product2", 12),
]

# def sort_items(item):
#     return item[1]


items.sort(key=lambda item:item[1], reverse=True)
print(items)



# Map function
fruits = [
    ("mango", 36),
    ("apple", 8),
    ("orange", 23)]



prices = []

for fruit in fruits:
    prices.append(fruit[1])

print(prices)



# implementing the same logic using map and lambda functions
prices = list(map(lambda fruit:fruit[1], fruits))

print(prices)



# filter function
expensiveFruits = []

for fruit in fruits:
    if fruit[1] > 10:
        expensiveFruits.append(fruit)

print(expensiveFruits)


# # implementing same logic with lambda
expensiveFruits = list(filter(lambda fruit:fruit[1] > 10, fruits))
print(expensiveFruits)


# List Comprehensions
# syntax: [expression for item in items]

# implementing the map logic with list comprehensions
prices = [fruit[1] for fruit in fruits]
# print(prices)


# implementing the filter logic with list comprehensions
filter = [fruit for fruit in fruits if fruit[1] >= 10]
print(filter)


# Zip Functions
list1 = [1, 2, 3, 4]
list2 = [10, 20, 30, 40]

print(list(zip("abc", list1, list2)))


# Stacks - LAST IN FIRST OUT
browsing_session = []

# add stacks items
browsing_session.append(1)
browsing_session.append(2)
browsing_session.append(3)

# remove stack items
browsing_session.pop()

print(browsing_session)

if not []:
    print("stack empty")




# Queues - FIRST IN FIRST OUT
from collections import deque
queue = deque([])

queue.append(1)
queue.append(2)
queue.append(3)

queue.popleft()

print(queue)



# TUPLES = It is a read only list
point = (1, 2) + (3, 4) * 2

print(point)

# converting lists to tuples
letters = tuple("Hello")

print(letters)


# SWAPPING VARIABLES
x = 10
y = 11

x, y = y, x

print("x: ", x)
print("y: ", y)





