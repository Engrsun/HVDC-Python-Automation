#Open file in 'read' mode ('r')
with open('hvdc_log.txt', 'r') as file:
    print("\n--- Starting Log Scan ---\n")

    #Loop through each line in the file
    for line in file:

        #Use .strip() to remove the hidden newline character at the end
        clean_line = line.strip()

        print(f"Reading: {clean_line}\n")
    print('The end!\n')

#Old way

file = open('hvdc_log.txt')
for line in file:
    print(line)
file.close()  # You have to manually close the TV remote

print('\nThe modern way begin!\n')
#The Modern, Safe Way (The with statement):
with open('hvdc_log.txt', 'r') as fhand:
    for line in fhand:
        print(line)
# The file closes automatically when the block ends!


#In automation, you need to handle this gracefully. Let's combine open() with try/except from Lesson 5.

filename = input("Enter the file name: ")

try:
    #Try to open the file
    with open (filename, 'r') as fhand:
        print(f"\n--- Successfully opened {filename} ---")
        for line in fhand:
            print(line.strip().upper())
except FileNotFoundError:
    #This runs if the file doesn't exist
    print(f"\nError: The file '{filename}' was not found.")
    print("Please check the spelling and try again.")

#Set up counters
total_lines = 0
trip_count = 0

print("--- Scanning HVDC Log for TRIP Events ---")

with open('hvdc_log.txt', 'r') as fhand: #fhand - file handler
    for line in fhand:
        #1. Count evry line
        total_lines += 1

        #2. Check if "TRIP" is in this specific line
        if "[TRIP]" in line:
         trip_count += 1
        print(f"Found a trip event: {line.strip()}")
print("\n--- Scan Complete ---")
print(f"Total lines scanned: {total_lines}")
print(f"Total TRIP events found: {trip_count}\n")
