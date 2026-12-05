import pyvisa
from pyvisa import ResourceManager

print("--- Connecting to Simulated Oscilloscope ---")

# 1. Create the simulated backend and explicitly load the YAML file
# This is the official way to load custom simulators in pyvisa
rm = ResourceManager("@sim")
rm.visalib.simulate = "03_pandas_numpy/scope_sim.yaml"

# 2. List resources (this forces it to read the file)
resources = rm.list_resources()
print(f"Found: {resources}")

# 3. Open the connection
if resources:
    # We specify the read/write termination so it knows where the message ends
    inst = rm.open_resource("ASRL1::INSTR", read_termination='\n', write_termination='\n')
    
    # 4. Ask the question
    print("Sending *IDN?...")
    idn = inst.query("*IDN?")
    
    print(f"Instrument ID: {idn.strip()}")
    inst.close()
else:
    print("No instruments found.")