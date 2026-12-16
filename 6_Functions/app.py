# # FUNCTION DEFINITION
# def greet():
#     print("Hello there!")
#     print("Welcome!")

# greet()

# # PARAMETERS AND ARGUMENTS
# def greetVisitor(firstName, lastName):
#     print(f"Hi {firstName} {lastName}.")
#     print("Welcome!")

# greetVisitor("Godsway", "Addo")
# greetVisitor("Peter", "Dawoe")


# # TYPES  OF FUNCTIONS
# # 1. functions that perform a task
# def greeting(name):
#     print(f"Hello, {name}!")

# greeting("Godsway")


# # 2. functions that calculate a value
# def getGreeting(name):
#     return f"Hello, {name}!"

# message = getGreeting("Ben")

# print(message)


# # In python functions return None by default if the programmer does not return anything
# print(print())


# # Keyword Arguments
# def increament(number, by):
#     return number + by

# print(increament(5, by=3))



# # Default Parameters
# def decreament(number, by=2):
#     return number - by

# print(decreament(10))


# # Passing Variable Number of Arguments(prefix the parameter with an asteris)
# def multiply(*numbers):
#     total = 1

#     for number in numbers:
#         total *= number

#     return total

 
# print(multiply(3, 5, 2, 6, 6, 9))



# # **Args
# def saveStudent(**student):
#     print(student)

# saveStudent(id=2526140138, name="Godsway Addo", age=25)



# # EXERCISE 1
# def fizzBuzz(input):
#     print("Input:", input)

#     if (input % 3 == 0) and (input % 5 == 0):
#         return "FizzBuzz"
#     elif (input % 3 == 0):
#         return "Fizz"
#     elif (input % 5 == 0):
#         return "Buzz"
#     else:
#         return input


# print(fizzBuzz(7))




# # Exercise 2 — Creating Your First SOC Function
# # A SOC analyst needs a reusable function to display security alerts.

# # Tasks:
# # 1. Define a function called displayAlert().
# # 2. The function should accept three parameters:
# #    - alertType
# #    - sourceIP
# #    - severityLevel
# # 3. Print a formatted security alert using an f-string.
# # 4. Call the function three times with different arguments.
# # Expected output example:
# # ===== SECURITY ALERT =====
# # Alert Type: Failed Login
# # Source IP: 192.168.1.10
# # Severity: High
# # ==========================

# # Challenge: Explain the difference between a function parameter and an argument using your code.

# def displayAlert(alertType, sourceIP, severityLevel):
#     return f"""
#     ===== SECURITY ALERT =====
#     Alert Type: {alertType}
#     Source IP: {sourceIP}
#     Severity: {severityLevel}
#     ==========================
#     """


# print(displayAlert("Failed Login", "192.15.90.1", "High"))
# print(displayAlert("Info", "10.15.10.1", "Normal"))
# print(displayAlert("Failed Login", "197.5.70.10", "Low"))

# # Challenge: Explain the difference between a function parameter and an argument using your code.
# # "alertType" in my function definition is a parameter whiles "Failed Login" in the call to the function is an argumnet




# # Exercise 3 — Function with Default Parameters
# # You are developing an alert classification function.

# # Create a function called classifyAlert() with these parameters:
# # - alertType
# # - severityLevel, with a default value of "Medium"
# # - status, with a default value of "Under Investigation"
# # Tasks:
# # 1. Define the function using the specified default parameters.
# # 2. Print all three values.
# # 3. Call the function with only alertType.
# # 4. Call it with alertType and severityLevel.
# # 5. Call it with all three arguments.
# # Challenge: Call the function using keyword arguments and deliberately change the order in which you supply the arguments.

# def classifyAlert(alertType, severityLevel = "Medium", status = "Under Investigation"):
#     return f"""
#     === ALERT CLASSIFICATION ===
#     Alert Type: {alertType}
#     Severity Level: {severityLevel}
#     Status: {status}
#      """

# print(classifyAlert("Failed Login"))
# print(classifyAlert("INFO", "Low"))
# print(classifyAlert("Failed Login", "High", "Not Investigated"))

# # Challenge: Call the function using keyword arguments and deliberately change the order in which you supply the arguments.
# print(classifyAlert(status="Not Investigated", alertType="INFO", severityLevel="LOW"))
# # from the result the arguments were still assisgned to the desired parameter despite changing their position.
# # My conclusion: the order of passing keyword argumnets is not important


# # Exercise 4 — Positional and Keyword Arguments
# # Create a function called createUserAccount() that accepts:
# # - userName
# # - department
# # - role
# # - accountStatus
# # Tasks:
# # 1. Define the function.
# # 2. Print a formatted user account report.
# # 3. Call the function using positional arguments.
# # 4. Call it again using keyword arguments.
# # 5. Call it using a combination of positional and keyword arguments.
# # Challenge: What happens if you provide a positional argument after a keyword argument in a function call? Test your understanding.

# def createUserAccount(userName, department, role, accountStatus):
#     return f"""
#      === USER ACCOUNT REPORT ===
#      Username: {userName}
#      Department: {department}
#      Role: {role}
#      Account Status: {accountStatus}
#      ============================
#      """

# print(createUserAccount("Godsway", "SOC", "Security Analyst", "Active"))
# print(createUserAccount(accountStatus="Locked", role="Incident Responder", department="SOC" ,userName="Kofi"))
# print(createUserAccount("Peter", role="Security Analyst", department="SOC", accountStatus="Active"))

# # Challenge: What happens if you provide a positional argument after a keyword argument in a function call? Test your understanding.
# # I got an error. Positional arguments cannot come after keyword argumnets




# # Exercise 5 — Passing a Variable Number of Arguments (*args)
# # A SOC analyst needs a function that can process any number of suspicious IP addresses.

# # Define:
# # def investigateIPs(*ipAddresses):

# # Tasks:
# # 1. Define the function using *args.
# # 2. Use a for loop inside the function to examine every IP address.
# # 3. Print each IP address with the message "Investigating IP:".
# # 4. Call the function with two IP addresses.
# # 5. Call it again with five IP addresses.
# # 6. Call it without supplying any arguments.
# # Challenge: Display the total number of IP addresses supplied in each function call.

# # Concept to understand: *args allows a function to receive a variable number of positional arguments. Inside the function, the collected arguments are available as a tuple.

# def investigateIPs(*ipAddresses):
#     totalIPs = 0
#     for IP in ipAddresses:
#         totalIPs += 1
#         print(f"Investigating IP: {IP}")
#     else:
#         print("Total IPs: ", totalIPs)


# investigateIPs("10.4.20.4", "190.86.2.15")
# print("")
# investigateIPs("10.3.10.6", "193.25.7.32", "190.3.70.0", "195.70.4.10", "10.10.4.30")
# print("")
# investigateIPs()



# # Exercise 6 — Keyword Variable Arguments (**kwargs)
# # You are building a function that generates flexible security incident reports.

# # Define:
# # def generateIncidentReport(**incidentDetails):

# # Tasks:
# # 1. Define the function using **kwargs.
# # 2. Use a for loop to display every key and its corresponding value.
# # 3. Call the function with the following information:
# #    - incidentID
# #    - sourceIP
# #    - attackType
# #    - severity
# #    - analyst
# # 4. Call it again with additional information, such as affectedSystem and incidentStatus.
# # 5. Print the total number of incident details supplied.
# # Challenge: Explain the difference between *args and **kwargs.


# def generateIncidentReport(**incidentDetails):
#     print(f"Total Incident Details Supplied: {len(incidentDetails)}")
#     print("")

#     print("=== INCIDENT REPORT ===")
#     for item in incidentDetails:
#         print(f"{item}: {incidentDetails[item]}")

# # generateIncidentReport(incidentID=6453, sourceIP="10.36.73.3", attackType="Brute force", severity="High", analyst="Godfidence")
# generateIncidentReport(incidentID=6453, sourceIP="10.36.73.3", attackType="Brute force", severity="High", analyst="Godfidence", affectedSystem="Server2", incidentStatus="Under Investigation")

# # Challenge: Explain the difference between *args and **kwargs.
# # *args are passed as a tuple to the function while **args are passed as a dictionary to the function





# # Exercise 7 — Understanding Variable Scope
# # Study the following code:
# analystName = "Godsway"
# alertCount = 10

# def investigateAlert():  
#     alertCount =  5    
#     alertType = "Brute Force Attack"    
#     print(analystName)    
#     print(alertCount)    
#     print(alertType)
    
# investigateAlert()
# print(analystName)
# print(alertCount)


# # Tasks:
# # 1. Predict the output before running the code.
# # 2. Identify the global variables.
# # 3. Identify the local variables.
# # 4. Explain why analystName can be accessed inside the function.
# # 5. Explain why the value of alertCount outside the function remains unchanged.

# # 2. Identify the global variables.
# # analystName = "Godsway"
# # alertCount = 10

# # 3. Identify the local variables.
# # alertCount = 5    
# # alertType = "Brute Force Attack" 

# # 4. Explain why analystName can be accessed inside the function.
# # because its a global variable and theres no local variable with the same name to override it

# # 5. Explain why the value of alertCount outside the function remains unchanged.
# # beacause the scope of the local variable is limited only to the function and unique from the external or global variable, hence goes out of scope after the function execution. its a global variable




# # Exercise 8 — Combining Default Parameters and Keyword Arguments
# # You are developing a function to calculate the risk score of a security incident.

# # Define:
# # def calculateRiskScore( failedLogins,    affectedSystems,    severityMultiplier=2,    exposureMultiplier=1):

# # Use this formula:
# # \[
# # RiskScore = (failedLogins + affectedSystems)
# # \times severityMultiplier \times exposureMultiplier
# # \]

# # Tasks:
# # 1. Define the function with the specified parameters.
# # 2. Calculate the risk score using the formula.
# # 3. Return the calculated score using return.
# # 4. Call the function with only the two required arguments.
# # 5. Call it again while overriding severityMultiplier.
# # 6. Call it using keyword arguments to change both multipliers.
# # 7. Print the results of all three calls.
# # Challenge: Explain the difference between print() and return in a function.


# def calculateRiskScore(failedLogins, affectedSystems, severityMultiplier=2, exposureMultiplier=1):
#     return (failedLogins + affectedSystems) * severityMultiplier * exposureMultiplier



# print("Risk Score: ", calculateRiskScore(8, 2))
# print("Risk Score: ", calculateRiskScore(8, 2, 4))
# print("Risk Score: ", calculateRiskScore(failedLogins=6, affectedSystems=5, severityMultiplier=3, exposureMultiplier=2))

# # Challenge: Explain the difference between print() and return in a function.
# # return gives back the output of the function while print() prints the output of the function on to the terminal


# # Exercise 9 — Combining *args and Default Parameters
# # A SOC analyst wants to calculate the average response time for security incidents.

# # Define a function called:
# # def calculateAverageResponseTime(*responseTimes):

# # Tasks:
# # 1. Accept any number of response times.
# # 2. Calculate their total using a for loop.
# # 3. Calculate and return the average.
# # 4. Call the function with these response times:
# # responseTimes = [12, 18, 25, 10, 15]
# # 5. Print the returned average.

# # Challenge: Modify the function to accept a default parameter called unit, with a default value of "seconds", and include that unit in the output.

# def calculateAverageResponseTime(*responseTimes, unit="seconds"):
#     totalResponseTime = 0
#     averageResponseTime = 0

#     for time in responseTimes:
#         totalResponseTime += time
#     else:
#         averageResponseTime = totalResponseTime / len(responseTimes)

#     return str(averageResponseTime) + unit


# print("Average Response Time: ", calculateAverageResponseTime(12, 18, 25, 10, 15))



# # Exercise 10 — Mini SOC Alert Management System
# # You are developing a reusable SOC alert management system.

# # Create the following functions:

# # Function 1: registerAlert()

# # Parameters:
# # - alertID
# # - alertType
# # - sourceIP
# # - severity="Medium"
# # It should return a formatted alert report.

# def registerAlert(alertID, alertType, sourceIP, severity="Medium"):
#     return f"""
#      === ALERT REPORT ===
#      Alert ID: {alertID}
#      Alert Type: {alertType}
#      Source IP: {sourceIP}
#      Severity: {severity}
#      ====================
#      """


# print(registerAlert(65476, "INFO", "194.33.5.33"))
# print(registerAlert(454536, "FAILED-LOGIN", "194.3.50.3"))


# # Function 2: calculateAlertRisk()

# # Parameters:
# # - failedAttempts
# # - threshold=5
# # It should return "High Risk" if failed attempts are greater than or equal to the threshold; otherwise, return "Low Risk".

# def calculateAlertRisk(failedAttempts, threshold=5):
#     return "High Risk" if failedAttempts >= threshold else "Low Risk"

# print(calculateAlertRisk(3))
# print(calculateAlertRisk(7))



# # Function 3: displayInvestigationTeam()

# # Use *args to accept any number of analyst names and display them.

# def displayInvestigationTeam(*names):
#     print("Investigation Team")
#     for name in names:
#          print(name)

# displayInvestigationTeam("joe", "ben", "kofi")
# displayInvestigationTeam("Atsu", "Godfidence", "johnson", "peter")


# # Tasks:
# # 1. Create all three functions.
# # 2. Call each function at least twice.
# # 3. Store the returned values from the first two functions in variables.
# # 4. Display the results.
# # 5. Use different arguments in each function call.





# Exercise 11 — Final Challenge: SOC Incident Analysis Engine

# This is your main practical challenge. You will design a small, reusable incident analysis engine using the concepts you've learned.

# Your system should support multiple incident records.

# Create these functions:

# Function 1: analyseIncident()

# Parameters:
# - incidentID
# - sourceIP
# - failedAttempts
# - severity="Medium"

# Requirements:
# - Print the incident information.
# - Determine whether the failed attempts meet a threshold of 5.
# - Return "Suspicious Activity" or "Normal Activity".

def analyseIncident(incidentID, sourceIP, failedAttempts, severity="Medium"):
    print(f"""
     === INCIDENT ANALYSIS ===
     Incident ID: {incidentID}
     Source IP: {sourceIP}
     Failed Attempts: {failedAttempts}
     Severity: {severity}
     ==========================
     """)
    return "Suspicious Activity" if failedAttempts >= 5 else "Normal Activity"


# print(analyseIncident(5646, "10.3.29.30", 5, "High"))



# Function 2: calculateTotalIncidents(*incidentCounts)

# Requirements:
# - Accept any number of incident counts.
# - Calculate and return their total.

def calculateTotalIncidents(*incidentCounts):
    totalCount = 0
    for count in incidentCounts:
        totalCount += count

    return totalCount


# print("Total Incidents: ", calculateTotalIncidents(4, 7, 3, 8))



# # Function 3: generateAnalystReport(analystName, department="Security Operations", *incidentTypes, **additionalDetails)

# # Requirements:
# # - Display the analyst's name.
# # - Display the department.
# # - Display all incident types supplied.
# # - Display all additional details supplied as keyword arguments.

def generateAnalystReport(analystName, *incidentTypes, department="Security Operations", **additionalDetails):
    
    return f"""
     === ANALYST REPORT ===
     Analyst's Name: {analystName}
     Department: {department}
     Incident Types: {incidentTypes}
     Additional Details: {additionalDetails}
     """

# print(generateAnalystReport("joe", "Info", "Failed-login",department="SOC", status="Under Investigation", severity="High"))


# Function 4: displaySystemStatus(status="Operational")

# Requirements:
# - Display the current system status.
# - Use the default parameter if no status is supplied.

def displaySystemStatus(status="Operational"):
    return status


print("System Status: ", displaySystemStatus())


# Your final tasks:
# 1. Define all four functions.
# 2. Call each function with appropriate arguments.
# 3. Demonstrate positional arguments, keyword arguments, default parameters, *args, and **kwargs.
# Important technical detail: In Function 3, the parameter order is intentional. Python requires parameters with default values to appear after required parameters, while *args and **kwargs have their own placement rules. Test your function definition carefully.

