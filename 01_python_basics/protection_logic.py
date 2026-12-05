#The Protection Trip Function Imagine you are verifying a protection relay. 
# The relay must send a TRIP signal if the DC voltage exceeds 320.0 kV (Overvoltage) or drops below 280.0 kV (Undervoltage).
#Let's write a function called check_dc_voltage that takes a voltage reading and returns the relay's status.

#Function
def check_dc_voltage(voltage):
    #check for Overvoltage
    if voltage > 320.0:
        return "TRIP: Overvoltage"
    
    #Check for Undervoltage
    elif voltage < 280.0:
        return "TRIP: Undervoltage"
    
    #If neither is true, the system is healthy
    else:
        return "NORMAL"
    
# --- Now, let's simulate an automated test sequence ---
# Notice how we don't use input() here. We just pass test cases directly!
 
print("--- Starting HVDC Protection Verification ---")

# Test 1: Normal operating voltage
result1 = check_dc_voltage(300.0)
print("Test 1 (300 kV):", result1)

# Test 2: Simulating a fault (Overvoltage)
result2 = check_dc_voltage(335.5)
print("Test 2 (335.5 kV):", result2)

# Test 3: Simulating a fault (Undervoltage)
result3 = check_dc_voltage(275.0)
print("Test 3 (275 kV):", result3)


#Function to add two numbers

def addtwo(a,b):
    added = a+b
    return added

x = addtwo(3,5)
print(f'X = {x}')

#No.2
def sum(c,d):
    return c+d

y = sum(5,10)
print('y =',y)

#calculating the required cooling pump speed for an HVDC valve.

# 1. Define the logic (No input() in here!)
def compute_cooling_pump(load, multiplier):
    print("--- Running compute_cooling_pump ---")
    
    if load > 40:
        # High load logic
        base_speed = multiplier * load
        boost = (load - 40.0) * (multiplier * 0.5)
        total_speed = base_speed + boost
    else:
        # Normal load logic
        total_speed = load * multiplier
        
    return total_speed  # <-- This sends the answer back out

# 2. Get user input (Outside the function)
sh = input("Enter Valve Load (MW): ")
sr = input("Enter Base Cooling Multiplier: ")

fh = float(sh)
fr = float(sr)

# 3. Call the function and store the result
final_speed = compute_cooling_pump(fh, fr)

# 4. Print the result
print("Required Pump Speed:", final_speed)

#The Emergency Stop
#Let's apply this exactly to your HVDC context. 
# Imagine you are writing a terminal script for an engineer to manually trigger test fault injections. 
# The system should keep asking for commands until the engineer types "STOP".

print("HVDC Fault Injection Terminal Active.")
print("Type 'TRIP' to inject a fault, or 'STOP' to end the session.")

while True:
    command = input("Enter command: ")

    if command == "STOP":
        print("Ending session safely...")
        break #---This jumps out of the loop instantly

    elif command == "TRIP":
        print(">> FAULT INJECTED! Relay protection activated.")
    else:
        print("Unknown command. Try again.")
print("System is now locked.")


#.upper() or .lower()
print("Example 2: Type 'TRIP' to inject a fault, or 'STOP' to end the session.")

while True:
    command = input("Enter command: ")

    if command.upper() == "STOP":
        print("Ending session safely...")
        break #---This jumps out of the loop instantly

    elif command.upper() == "TRIP":
        print(">> FAULT INJECTED! Relay protection activated.")
    else:
        print("Unknown command. Try again.")
print("System is now locked.")



#Imagine you are running an automated test suite on three different protection relays

# A list of relay test cases (Strings)
test_cases = ["Overvoltage_Trip", "Undervoltage_Trip", "Normal_Operation"]

print("--- Starting HVDC Relay Verification ---")

#Loop through each test case in the list
for test in test_cases:
    print(f"Executing test: {test} ... PASSED")

print("--- All relay tests completed ---")
