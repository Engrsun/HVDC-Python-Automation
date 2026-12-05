import numpy as np
import matplotlib.pyplot as plt #<-- NEW IMPORT

# 1. TIME ARRAY (np.linspace)
# np.linspace(start, stop, num) creates an array of numbers.
# Here, we create 1000 points between 0 and 0.1 seconds.
time = np.linspace(0, 0.1, 1000)

# 2. GENERATE SINE WAVE (np.sin)
# np.sin() applies the sine math to every single point in the array at once.
# 2 * np.pi * 50 is the formula for a 50 Hz frequency.
# The 100 is the amplitude (100 kV).
voltage = 100*np.sin(2*np.pi*50*time)

# 3. INJECT A FAULT
# We want the voltage to drop to 0 at exactly 0.05 seconds.
fault_time = 0.05
# This line means: "For every time value greater than 0.05, set the voltage to 0"
voltage[time > fault_time] = 0.0

# 4. FIND THE FAULT (np.where)
# np.where(condition) returns the indices (row numbers) where the condition is true.
# Here, we ask: "Where is the voltage less than 10 kV?"
fault_indices = np.where(voltage < 10.0)

# We grab the very first index where this happened
first_fault_index = fault_indices[0][0]

# We use that index to find the exact timestamp in our time array
detected_time = time[first_fault_index]

# Print the results
print(f"Inject fault at: {fault_time} seconds")
print(f"Detected fault crossing at: {detected_time:.4f} seconds")
# Calculate the delay in milliseconds
print(f"Detection delay: {(detected_time - fault_time)*1000:.2f} ms\n")



#We need to tell the script: "Don't start looking for the fault until after the fault time."

time = np.linspace(0, 0.1, 1000)
voltage = 100 * np.sin(2 * np.pi * 50 * time)

fault_time = 0.05
voltage[time > fault_time] = 0.0

# THE FIX: Only look for the fault AFTER the fault_time
# The '&' means "AND". So it must be BOTH time > 0.05 AND voltage < 10.
fault_indices = np.where((time > fault_time) & (voltage < 10.0))

first_fault_index = fault_indices[0][0]
detected_time = time[first_fault_index]

print(f"Injected fault at: {fault_time} seconds")
print(f"Detected fault crossing at: {detected_time:.4f} seconds")
print(f"Detection delay: {(detected_time - fault_time) * 1000:.2f} ms")


# we use another incredibly powerful library called Matplotlib. It is the standard graphing library in Python.

print(f"\n Plot starts here\n")
time = np.linspace(0, 0.1, 1000)
voltage = 100 * np.sin(2 * np.pi * 50 * time)

fault_time = 0.05
voltage[time > fault_time] = 0.0

fault_indices = np.where((time > fault_time) & (voltage < 10.0))
first_fault_index = fault_indices[0][0]
detected_time = time[first_fault_index]

print(f"Injected fault at: {fault_time} seconds")
print(f"Detected fault crossing at: {detected_time:.4f} seconds")
print(f"Detection delay: {(detected_time - fault_time) * 1000:.2f} ms")

# ==========================================
# NEW PLOTTING CODE BELOW
# ==========================================

# 1. Create the plot with the time and voltage arrays
plt.plot(time, voltage, label="Voltage (kV)")

# 2. Add a red vertical line where the fault was detected
plt.axvline(x=detected_time, color='red', linestyle='--', label="Fault Detected")

# 3. Add titles and labels
plt.title("HVDC Simulated Fault Waveform")
plt.xlabel("Time (seconds)")
plt.ylabel("Voltage (kV)")
plt.grid(True)
plt.legend()

# 4. Show the graph!
plt.show()