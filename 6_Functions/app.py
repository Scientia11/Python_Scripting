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


