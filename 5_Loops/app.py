# FOR LOOP
for number in range(2, 10, 2):
    print("Attempt", number, number * ".")


# Multiples of 3
for multiplesOfThree in range(3, 31, 3):
    print(multiplesOfThree)


# numbers divisible by 3 and 5 between 1-50
for number in range(1, 50):
    if (number % 3 == 0) and (number % 5 == 0):
        print(number)


# Even vumbers between 1-51
for evenNumber in range(2, 51, 2):
    print(evenNumber)



# FOR ELSE
successful = False

for number in range(3):
   print("Attempt", number + 1)
   if successful:
      print("Successful")
      break
else: 
   print("Unsuccessful login, 3 failed attempts!")
#    the else block run if the for loop complete without an early termination(break)


# NESTED LOOPS
for x in range(5):
    for y in range(3):
        print(f"({x}, {y})")



# ITERABLES
# range()
for number in range(3):
    print(number)


# strings
for letter in "Python":
    print(letter)


# list
marks = [58, 89, 75, 75]

for mark in marks:
    print(mark)


# WHILE LOOPS
command = ""

while command.lower() != "quit":
    command = input(">")
    print("ECHOE", command)


# Infinite Loops
# These are loops in which the test condition ia always true hence the loop run forever and should be avoided


# Practice Exercise: Write a program to print even numbers between 1 and 10
evenNumbersCount = 0

for number in range(1, 10):
    if number % 2 == 0:
        print(number)
        evenNumbersCount += 1
else:
    print(f"We have {evenNumbersCount} even numbers")


# Exercise 1: Basic for loop
# A SOC analyst has a list of suspicious IP addresses:
suspiciousIPs = ["192.168.1.10",    "10.0.0.25",    "172.16.0.8",    "192.168.1.50",    "10.0.0.100"]

# Tasks:
# 1. Use a for loop to print each IP address.
# 2. Modify your loop to print each IP address alongside the message "Suspicious IP detected:".
# 3. Explain what happens when the loop processes each item.

# ANSWER
# 1. Use a for loop to print each IP address.
# 2. Modify your loop to print each IP address alongside the message "Suspicious IP detected:".
for IPAddress in suspiciousIPs:
    print(f"Suspicious IP detected: {IPAddress}")


# 3. Explain what happens when the loop processes each item.
# In each iteration, a suspicious IP in the suspiciousIP addreses array is set to IPAddress





# Exercise 2: Analysing failed login attempts
# A security log contains the following failed login attempts:
failedLogins = [3, 7, 2, 10, 5, 1, 8]

# Tasks:
# 1. Use a for loop to print each failed login count.
# 2. Print "High number of failed attempts" whenever the count is greater than or equal to 5.
# 3. Print "Normal activity" whenever the count is below 5.

# ANSWER
for loginCount in failedLogins:
    if loginCount >= 5:
        print(f"High number of failed attempts: {loginCount}")
    else: 
        print(f"Normal activity: {loginCount}")




# Exercise 3: Calculating total security alerts
# A SOC team recorded the following alerts during a shift:
alertCounts = [12, 8, 15, 6, 9]

# Tasks:
# 1. Create a variable called totalAlerts and initialise it to 0.
# 2. Use a for loop to add each alert count to totalAlerts.
# 3. Print the total number of alerts after the loop finishes.
# 4. Explain why totalAlerts must be initialised before the loop.

# ANSWER
totalAlerts = 0

for alert in alertCounts:
    totalAlerts += alert

print(f"Total Alerts: {totalAlerts}")

# 4. Explain why totalAlerts must be initialised before the loop.
# Because we are going to modify it to hold the result of the addition in the loop after each iteration




# Exercise 4: Understanding for...else
# A SOC analyst is searching for a particular suspicious IP address:
suspiciousIPs = ["192.168.1.10", "10.0.0.25", "172.16.0.8", "192.168.1.50"]
targetIP = "8.8.8.8"

# Tasks:
# 1. Use a for loop to search for targetIP.
# 2. If the IP is found, print "Target IP found!".
# 3. Use a for...else structure to print "Target IP not found!" if the loop completes without finding it.
# 4. Change targetIP to "8.8.8.8" and observe the output.
# Important: In Python, the else block of a for loop executes when the loop finishes normally without encountering a break.

# ANSWER
for IP in suspiciousIPs:
    if (IP == targetIP):
        print("Target IP found!")
        break
else:
    print("Target IP not found!")





# Exercise 5: Mini SOC investigation challenge
# You are investigating a list of login attempts:
loginAttempts = ["SUCCESS", "FAILED", "FAILED", "SUCCESS", "FAILED", "SUSPICIOUS"]

# Tasks:
# 1. Create two variables:
#    - successfulLogins = 0
#    - failedLogins = 0
# 2. Use a for loop to examine each login attempt.
# 3. If an attempt is "SUCCESS", increase successfulLogins by 1.
# 4. If an attempt is "FAILED", increase failedLogins by 1.
# 5. Use for...else to print "Investigation completed." after all attempts have been processed.
# 6. Print the total successful and failed login attempts.

# Bonus: Modify the investigation so that it searches for "SUSPICIOUS" in the list. If found, print "Suspicious activity detected!"; otherwise, use the loop's else block to print "No suspicious activity detected."


# ANSWER
successfulLogins = 0
failedLogins = 0
suspiciousActivity = "No suspicious activity detected."


for attempt in loginAttempts:
    if attempt == "SUCCESS":
        successfulLogins += 1
    elif attempt == "SUSPICIOUS":
        suspiciousActivity = "Suspicious activity detected!"
    else:
        failedLogins += 1
else:
    print(f"""
Investigation Completed.
Successful Logins: {successfulLogins}
Failed Logins: {failedLogins}
Suspicous Activity: {suspiciousActivity}
""")



# Exercise 6 — Network Port Enumeration
# A SOC analyst is investigating a host for potentially exposed network ports.
targetPorts = [21, 22, 23, 25, 53, 80, 110, 443, 445, 3389]

# Tasks:
# 1. Use a for loop to examine every port.
# 2. Print ports that are commonly associated with remote access or file-sharing risks: 21, 22, 23, 445, and 3389.
# 3. Use range() to generate numbers from 1 to 10 and print their squares.
# 4. Modify the first task so that each port is printed with its position in the list, starting from 1.
# Challenge: Explain the difference between range(1, 10) and range(1, 11).

# ANSWER
print("Exposed Remote Acess or File Sharing Ports")
for port in range(0, 10):
    if targetPorts[port] == 21 or targetPorts[port] == 22 or targetPorts[port] == 23 or targetPorts[port] == 445 or targetPorts[port] == 3389:
        print(f"port: {targetPorts[port]}, positon: {port + 1}")


print("")

print("Square of numbers from 1-10")
for number in range(1, 11):
    print(number * number)

# Challenge: Explain the difference between range(1, 10) and range(1, 11).
# range(1, 10) starts from 1 and end at 9
# range(1, 11) starts from 1 and end at 




# Exercise 7 — Password Character Analysis
# You are analysing a suspicious password recovered during a security investigation.
password = "Admin@2026Secure"

# Tasks:
# 1. Use a for loop to examine every character in the password.
# 2. Count how many characters are digits (0–9).
# 3. Count how many characters are uppercase letters.
# 4. Count how many characters are lowercase letters.
# 5. Count how many characters are special characters (characters that are neither uppercase, lowercase nor digits).
# 6. Print a summary of your findings.
# Hint: You can use string methods such as .isdigit(), .isupper(), and .islower().

# Challenge: Use string slicing to extract the first five and last six characters of the password.

# ANSWER
digitsCount = 0
upperCaseCount = 0
lowerCaseCount = 0
specialCharCount = 0

for char in password:
    if char.isdigit():
          digitsCount += 1
    elif char.isupper():
          upperCaseCount += 1
    elif char.islower():
          lowerCaseCount += 1
    else:
          specialCharCount += 1



report = f"""
==== PASSWORD CHARACTER ANALYSIS ====
Digits: {digitsCount}
Uppercase: {upperCaseCount}
Lowercase: {lowerCaseCount}
Special Characters: {specialCharCount}
======================================
"""
print(report)


print("")

# Challenge: Use string slicing to extract the first five and last six characters of the password.
print("First five characters: ", password[0:5])
print("Last six characters: ",password[-6:len(password)])




# Exercise 8 — Nested Loops: Security Event Matrix
# A SOC analyst is monitoring three servers. Each server has recorded several failed login attempts.
serverLogs = [ [2, 5, 1, 7], [8, 3, 6, 2], [1, 4, 9, 5]]

# Tasks:
# 1. Use nested for loops to print every failed login count.
# 2. Print the values in a structured format, identifying each server and its individual attempt count.
# 3. Calculate the total failed login attempts across all servers.
# 4. Count how many individual login counts are greater than or equal to 5.
# 5. Identify which server recorded the highest individual failed login count.

# ANSWER
totalFailedAttempts = 0
loginLimitCount = 0
highestFaildCount = 0
highestFaildCountServer = ""

for serverLog in range(0, len(serverLogs)):
    print(f"SERVER {serverLog + 1} LOGS")

    for log in serverLogs[serverLog]:
            if (log >= 5):
                  loginLimitCount += 1

            print(log)

            totalFailedAttempts += log

            if (highestFaildCount < log):
                  highestFaildCountServer = f"Server {serverLog + 1}"
else: 
      print("Total failed attempts: ", totalFailedAttempts)
      print("Login Limit Count: ", loginLimitCount)
      print("Highest attempts count server: ", highestFaildCountServer)
    




# Exercise 9 — Nested Loops: IP Address Investigation
# You have two lists containing IP addresses from different security logs.
internalIPs = ["192.168.1.10", "10.0.0.5", "172.16.0.8", "192.168.1.50"]
suspiciousIPs = ["10.0.0.5","8.8.8.8", "192.168.1.50", "45.33.32.156"]

# Your task is to identify IP addresses that appear in both lists.

# Tasks:
# 1. Use nested for loops to compare every IP in internalIPs with every IP in suspiciousIPs.
# 2. Print an IP address whenever a match is found.
# 3. Count the total number of matching IP addresses.
# 4. Print a message if no matching IP address is found.

totalMatchingIPs = 0

for internalIP in internalIPs:
    for suspiciousIP in suspiciousIPs:
        if (internalIP == suspiciousIP):
            print("Matching Suspicious IP: ", suspiciousIP)
            totalMatchingIPs += 1
else: 
    if totalMatchingIPs == 0:
        print("No matching IPs found")






# Exercise 10 — Mini SOC Log Analysis Engine
# This is your main challenge. You are building a basic log analysis engine that examines multiple security events.
securityLogs = ["2026-11-21 ALERT FAILED_LOGIN FROM 192.168.1.10", "2026-11-21 INFO USER_LOGIN FROM 10.0.0.5", "2026-11-21 ALERT MALWARE_DETECTED FROM 172.16.0.8", "2026-11-21 ALERT FAILED_LOGIN FROM 192.168.1.50", "2026-11-21 INFO SYSTEM_UPDATE FROM 10.0.0.10", "2026-11-21 ALERT UNAUTHORIZED_ACCESS FROM 45.33.32.156"]

# Tasks:
# 1. Use a for loop to examine each log entry.
# 2. Count the total number of logs containing "ALERT".
# 3. Count the number of logs containing "FAILED_LOGIN".
# 4. Count the number of logs containing "MALWARE_DETECTED".
# 5. Use string methods to convert each log entry to uppercase before analysing it.
# 6. Use string slicing to extract the date from each log entry.
# 7. Extract the IP address from each log entry using string slicing.
# 8. Use a nested loop to compare the extracted IP addresses against this list:
# blockedIPs = [    "192.168.1.50",    "45.33.32.156"]
# 9. Print any log entry whose IP address appears in blockedIPs.
# 10. Print a final investigation summary containing all your counts.
# Bonus challenge: Use for...else to display "Log analysis completed successfully." after all log entries have been processed.

# ANSWER
totalAlertLogs = 0
totalFailedLogin = 0
totalMalwareDetected = 0
extractedDates = []
extractedIPs = []


for log in securityLogs:
    log = log.upper()

    date = log[0:10]
    extractedDates.append(date)

    # # IP = log[]
    # counter = 0
    # for itemIndex in range(0, len(log)):
    #     if log[itemIndex] == " ":
    #         counter += 1
    #         print("index: ",itemIndex,"counter:", counter)


    #         while counter == 4:
    #             IP = log[counter:]
    #             extractedIPs.append(IP)
    #             break


    if ("ALERT" in log):
        totalAlertLogs += 1

    if ("FAILED_LOGIN" in log):
        totalFailedLogin += 1

    if ("MALWARE_DETECTED" in log):
        totalMalwareDetected += 1

    


print("EXTRACTED DATES")
for date in extractedDates:
    print(date)

# for IP in extractedIPs:
#     print(IP)

print("")
print("Total ALERT Logs: ", totalAlertLogs)
print("Total FAILED_LOGIN Logs: ", totalFailedLogin)
print("Total MALWARE_DETECTED Logs: ", totalMalwareDetected)




# Exercise 11 — Failed Login Monitoring
# You are monitoring repeated failed login attempts against a server.
failedAttempts = 0
maximumAttempts = 5

# Tasks:
# 1. Use a while loop to simulate five failed login attempts.
# 2. Increase failedAttempts by 1 during each iteration.
# 3. Display the current attempt number.
# 4. When the number of attempts reaches 3, print "WARNING: Multiple failed login attempts detected!".
# 5. When the attempts reach 5, print "ALERT: Account temporarily locked!".
# 6. Ensure the loop terminates when the maximum attempts are reached.

print("Failed Login Monitoring")
while failedAttempts <= 5:
    print(f"Attempts Count: {failedAttempts}")

    if failedAttempts == 3:
        print("WARNING: Multiple failed login attempts detected!")

    if failedAttempts == 5:
        print("ALERT: Account temporarily locked!")

    failedAttempts += 1
    print("")



# Exercise 12 — Password Authentication System
# You are developing a basic authentication system.
correctPassword = "SOC@2026"
attempts = 0
maximumAttempts = 3

# Tasks:
# 1. Use a while loop to allow the user to enter a password.
# 2. If the password is correct, display "Access granted!" and terminate the loop.
# 3. If the password is incorrect, increase the attempt counter.
# 4. Display the number of attempts remaining.
# 5. If the user exhausts all three attempts, display "ACCESS DENIED: Account locked!".
# 6. Ensure the user cannot continue entering passwords after exhausting the attempts.
# Challenge: Use a Boolean variable called authenticated to control the loop rather than relying only on the attempt counter.

userPassword = ""

while userPassword != correctPassword:
    print(f"Remaining Attempts: {maximumAttempts - attempts}")
    userPassword = input("Enter your password: ")

    attempts += 1

    if userPassword == correctPassword:
        print("Access granted!")
        break
    elif attempts == maximumAttempts:
        print("ACCESS DENIED: Account locked!")
        break

    print("")




# Exercise 13 — Network Threat Detection
# A SOC analyst is monitoring incoming connection attempts from a particular IP address.
connectionAttempts = [2, 4, 7, 1, 9, 3, 12, 5]
index = 0
suspiciousThreshold = 8

# Tasks:
# 1. Use a while loop to examine every item in connectionAttempts.
# 2. Print each connection count.
# 3. Whenever a connection count is greater than or equal to 8, print "Suspicious connection activity detected!".
# 4. Count the number of suspicious connection events.
# 5. Count the total number of connection attempts across all recorded entries.
# 6. After processing the list, display a summary of your findings.
# Challenge: Modify your program to stop processing immediately when the first connection count greater than or equal to 8 is detected. Use break.

suspiciousConnections = 0
totalConnections = 0

while index < len(connectionAttempts):
    print("Attempts: ",connectionAttempts[index])

    if connectionAttempts[index] >= 8:
        print("Suspicious connection activity detected!")
        suspiciousConnections += 1

    totalConnections += connectionAttempts[index]

    print("")

    index += 1


threatReport = f"""
==== NETWORK THREAT DETECTION REPORT ====
Suspicious Connections: {suspiciousConnections}
Total Connections: {totalConnections}
"""

print(threatReport)



# Exercise 14 — SOC Alert Investigation Menu
# You are building a simple command-line SOC investigation menu.

# Your program should repeatedly display the following options:
# ===== SOC INVESTIGATION MENU =====

# 1. View security alert
# 2. View incident status
# 3. View analyst information
# 4. Exit

# Select an option:

# Tasks:
# 1. Use a while loop to keep displaying the menu.
# 2. Accept the user's selection using input().
# 3. If the user enters 1, display "Displaying security alerts...".
# 4. If the user enters 2, display "Current incident status: Under Investigation".
# 5. If the user enters 3, display "Analyst: SOC Analyst Level 1".
# 6. If the user enters 4, display "Exiting investigation system..." and terminate the loop.
# 7. If the user enters an invalid option, display "Invalid selection. Try again.".
# Challenge: Count the number of times the user selects an invalid option. When the count reaches 3, terminate the program and display "Too many invalid selections. Session terminated.".

menu = f"""
===== SOC INVESTIGATION MENU =====

1. View security alert
2. View incident status
3. View analyst information
4. Exit

"""
userInput = 0

while not userInput:
    print(menu)

    userInput = int(input("Select an option:"))

    if userInput == 1:
        print("Displaying security alerts...")
    elif userInput == 2:
        print("Current incident status: Under Investigation")
    elif userInput == 3:
        print("Analyst: SOC Analyst Level 1")
    elif userInput == 4:
        print("Exiting investigation system...")
        break
    else:
        print("Invalid selection. Try again.")
        userInput = 0

    



# Exercise 15 — Mini SOC Brute-Force Detection Simulator
# This exercise combines while loops, lists, conditional statements, Boolean variables, and counters.

# You are monitoring login attempts from multiple IP addresses.
loginAttempts = ["192.168.1.10",    "10.0.0.5",    "192.168.1.10",    "172.16.0.8",    "192.168.1.10",    "10.0.0.5",    "192.168.1.10",    "45.33.32.156"]
index = 0
targetIP = "192.168.1.10"
failedAttempts = 0
threshold = 3
attackDetected = False

# Tasks:
# 1. Use a while loop to examine every IP address in loginAttempts.
# 2. Compare each IP address with targetIP.
# 3. Every time the target IP appears, increase failedAttempts by 1.
# 4. Display the number of occurrences of the target IP.
# 5. When the number of occurrences exceeds the threshold, display "CRITICAL ALERT: Possible brute-force attack detected!".
# 6. Display the final number of occurrences after processing the list.

# Bonus challenges:
# - Modify the program to stop processing immediately when the target IP exceeds the threshold.
# - Use a Boolean variable called attackDetected to track whether a possible brute-force attack has been detected.
# - Explain the difference between using break and allowing the while loop to finish naturally.


while index < len(loginAttempts):
    if loginAttempts[index] == targetIP:
        failedAttempts += 1

        print(f"Login Attempts: {failedAttempts}")

        print("")

        attackDetected = failedAttempts > threshold

    if attackDetected:
        print("CRITICAL ALERT: Possible brute-force attack detected!")
        break

    index += 1

# - Explain the difference between using break and allowing the while loop to finish naturally.
# Break terminates the loop the moment the threshold is exceeded, without it the loop only terminate when index >= len(loginAttempts)




