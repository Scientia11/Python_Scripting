# FUNCTION DEFINITION
def greet():
    print("Hello there!")
    print("Welcome!")

greet()

# PARAMETERS AND ARGUMENTS
def greetVisitor(firstName, lastName):
    print(f"Hi {firstName} {lastName}.")
    print("Welcome!")

greetVisitor("Godsway", "Addo")
greetVisitor("Peter", "Dawoe")


# TYPES  OF FUNCTIONS
# 1. functions that perform a task
def greeting(name):
    print(f"Hello, {name}!")

greeting("Godsway")


# 2. functions that calculate a value
def getGreeting(name):
    return f"Hello, {name}!"

message = getGreeting("Ben")

print(message)


# In python functions return None by default if the programmer does not return anything
print(print())


# Keyword Arguments
def increament(number, by):
    return number + by

print(increament(5, by=3))



# Default Parameters
def decreament(number, by=2):
    return number - by

print(decreament(10))


# Passing Variable Number of Arguments(prefix the parameter with an asteris)
def multiply(*numbers):
    total = 1

    for number in numbers:
        total *= number

    return total

 
print(multiply(3, 5, 2, 6, 6, 9))



# **Args
def saveStudent(**student):
    print(student)

saveStudent(id=2526140138, name="Godsway Addo", age=25)



# EXERCISE 1
def fizzBuzz(input):
    print("Input:", input)

    if (input % 3 == 0) and (input % 5 == 0):
        return "FizzBuzz"
    elif (input % 3 == 0):
        return "Fizz"
    elif (input % 5 == 0):
        return "Buzz"
    else:
        return input


print(fizzBuzz(7))

