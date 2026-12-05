import csv

#1. A list of the csv files we created
file_to_read = [
    'sample_logs/log_01.csv',
    'sample_logs/log_02.csv',
    'sample_logs/log_03.csv',
    'sample_logs/log_04.csv',
    'sample_logs/log_05.csv'
]

#2. Print a nice header for our output
print(f"{'File Name':<25} | {'Peak Current (A)':<15} | {'Timestamp (s)'}")
print("-" * 65)

#3. Loop through every file in the list
for filename in file_to_read:
    try:
        #Open the file in read mode
        with open(filename, 'r') as f:
            #Use DictReader to automatically read the header and rows
            reader = csv.DictReader(f)

            # Setour starting baseline
            peak_current = 0.0
            peak_time = 0.0

            # Loop through each row in the current csv file
            for row in reader:
                # Convert the text from the csv into floats
                current = float(row['current'])
                time = float(row['timestamp'])

                #4. The Accumulator Logic
                if current > peak_current:
                    peak_current = current
                    peak_time = time
            #5. Print the final result for this file
            print(f"{filename:<25} | {peak_current:<15} | {peak_time}")

    except FileNotFoundError:
        print(f"{filename:<25} | ERROR: File not found")
    except Exception as e:
        print(f"{filename:<25} | ERROR: {e}")
print("\n--- Phase 1 Analyzer Complete ---\n")        



#To track both peak voltage and current, you just need to set up two independent accumulators inside the loop

files_to_read = [
    'sample_logs/log_01.csv', 
    'sample_logs/log_02.csv', 
    'sample_logs/log_03.csv', 
    'sample_logs/log_04.csv', 
    'sample_logs/log_05.csv'
]

# 1. Expand the table header to fit the new data
print(f"{'File Name':<22} | {'Peak Volt (kV)':<14} | {'V-Time (s)':<10} | {'Peak Cur (A)':<13} | {'I-Time (s)'}")
print("-" * 85)

for filename in files_to_read:
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            
            # 2. Set baselines for BOTH
            peak_current = 0.0
            current_time = 0.0
            
            peak_voltage = 0.0
            voltage_time = 0.0
            
            for row in reader:
                # 3. Extract ALL three columns from the CSV row
                current = float(row['current'])
                voltage = float(row['voltage'])
                time = float(row['timestamp'])
                
                # 4. Check for Peak Current
                if current > peak_current:
                    peak_current = current
                    current_time = time
                    
                # 5. Check for Peak Voltage
                if voltage > peak_voltage:
                    peak_voltage = voltage
                    voltage_time = time
        
        # 6. Print the expanded result row
        print(f"{filename:<22} | {peak_voltage:<14} | {voltage_time:<10} | {peak_current:<13} | {current_time}")
        
    except FileNotFoundError:
        print(f"{filename:<22} | ERROR: File not found")
    except Exception as e:
        print(f"{filename:<22} | ERROR: {e}")

print("\n--- Phase 1 Analyzer Complete ---")