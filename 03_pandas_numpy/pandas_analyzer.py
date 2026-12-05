import pandas as pd

#Read CSV file directly into a DataFrame (a table)
df = pd.read_csv('sample_logs/log_03.csv')

# Find the row with the highest current
peak_row = df.loc[df['current'].idxmax()]

# Print the results
print("--- Pandas Analysis of log_03.csv")
print(f"Peak Current: {peak_row['current']} A")
print(f"Timestamp: {peak_row['timestamp']} s")
print(f"Voltage at peak: {peak_row['voltage']} kV")



