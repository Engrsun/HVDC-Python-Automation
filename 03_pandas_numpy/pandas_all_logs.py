import pandas as pd
import glob

#1. Find all CSV files in the sanple_logs folder
file_list = glob.glob('sample_logs/*.csv')

print(f"\nFound {len(file_list)} files to analyze.\n")

# Loop through the list of files
for filename in file_list:
    #Read the peak row
    df = pd.read_csv(filename)

    #Find the peak row
    peak_row = df.loc[df['current'].idxmax()]

    # Print a clean summary
    print(f"{filename:<25} | Peak Current: {peak_row['current']} A at {peak_row['timestamp']} s\n")

    