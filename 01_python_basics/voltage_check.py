#Ask the user for the voltage
voltage_input = input("Enter voltage reading (V): ")
#Convert the text to a decimal number (float)
voltage = float(voltage_input)
#Now, check the voltage condition
if voltage > 240.0:
    print("WARNING: Overvoltage!")
elif voltage < 210.0:
    print("WARNING: Undervoltage!")
else:
    print("Voltage is Normal.")


#While Loop
# Initial HVDC Line Voltage (kV)
voltage = 320

print("Starting HVDC Voltage Drop Simulation...")

# Loop while voltage is above 280 kV
while voltage > 280:
    print(f"Current DC Voltage: {voltage} kV")
    
    # Simulate the voltage dropping by 5 kV
    voltage = voltage - 5

# This runs after the loop breaks
print(f"WARNING: Voltage dropped to {voltage} kV! Triggering Protection!")

#Ex2.0
i = 5
while i>0:
    print ('i >',i)
    i = i - 1
print('i < ',i)


#For Loop

# A list of our HVDC test cases
test_voltages = [280.5, 300.0, 325.5, 310.0]

print("--- Running Automated Voltage Checks ---")

# The 'for' loop automatically grabs each item one by one
for v in test_voltages:
    if v > 320.0:
        print(f"Voltage {v} kV: TRIP (Overvoltage)")
    elif v < 285.0:
        print(f"Voltage {v} kV: TRIP (Undervoltage)")
    else:
        print(f"Voltage {v} kV: NORMAL")

print("--- Test Suite Complete ---")

#Ex2.0
n = [0,1,2,4,5,6,7,8,10,12]
for j in n:
    if j > 7:
        print(f'The number {j} is greater than 7.')
    elif j < 5:
        print(f'The number {j} is lessthan than 5.')
    else:
        print(f'The number {j} is between 5 and 7')
print('Completed successfully')
