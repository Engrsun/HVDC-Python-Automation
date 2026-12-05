#Finding the Peak Fault Current
# Imagine you are reading a stream of current measurements from a relay during a fault. Let's find the peak current.

#A list of current readings (in Amps) during a fault event
current_readings = [12.5, 45.2, 88.9, 110.4, 105.2, 32.1]

#Step 1: Start with a baseline (0 or -1)

    #Create a counter starting from 0
serial_number = 0
peak_current = 0.0

print(f"\n{serial_number}. Initial Peak Current: {peak_current} A")

#Step 2: Loop through the readings

for reading in current_readings:
    #3: Check if this reading is bigger thanour record
    if reading > peak_current:
        peak_current = reading

        #Increase the counter by 1 Before printing
        serial_number = serial_number + 1
        print(f"{serial_number}. New peak found! Updated to: {peak_current} A")

#4: Print the final result
print(f"\nFinal Peak Current detected: {peak_current} A\n")



#Alternative
# 1. Define our list of current readings
current_readings = [12.5, 45.2, 88.9, 110.4, 105.2, 32.1]

# 2. Set our baseline peak
peak_current = 0.0

print(f"S/N: -1. Initial Peak Current: {peak_current} A")

# 3. Loop with enumerate to get both index and reading

#for index, reading in enumerate(current_readings, start=1):
    #...>>>>> If you want the output to start at S/N: 1 <<<<<<

for index, reading in enumerate(current_readings):
    
    # 4. Check if the reading is a new peak
    if reading > peak_current:
        peak_current = reading
        
        # 5. Print with the automatic index
        print(f"S/N: {index}. New peak found! Updated to: {peak_current} A")

print(f"\nFinal Peak Current Detected: {peak_current} A")



# Energy readings over 5 hours (MWh)
energy_readings = [120.5, 150.0, 98.2, 210.0, 175.5]

# 1. Start the accumulator at 0
total_energy = 0.0

print(f"Starting total energy: {total_energy} MWh\n")

# 2. Loop through the list
for reading in energy_readings:
    # 3. Add the current reading to the total
    total_energy = total_energy + reading #total_energy += reading
    
    # 4. Print the running total (exactly like Dr. Chuck's example)
    print(f"Added {reading} MWh. Running Total: {total_energy} MWh")

# 5. Print the final total
print(f"\nFinal Total Energy Transferred: {total_energy} MWh")



current_state = input("Enter system state (e.g., TRIP, NORMAL, ALARM): ").upper()

if current_state == "TRIP":
    print(">> EMERGENCY: Protection Relay Tripped!")
elif current_state < "NORMAL":
    print(">> State is alphabetically before NORMAL (e.g., ALARM). Warning!")
else:
    print(">> System is operating normally or in an unknown state.")

