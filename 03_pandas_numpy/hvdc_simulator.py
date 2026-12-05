import pyvisa

print("--- Connecting to Sunberg Energy HVDC C&P Simulator ---")

# 1. Connect to the custom YAML file
# (Notice we put the filename right before @sim)
rm = pyvisa.ResourceManager('03_pandas_numpy/my_hvdc_sim.yaml@sim')

# 2. Open the connection to the serial port
# (We set the read_termination to \n so Python knows when the reply ends)
instrument = rm.open_resource('ASRL1::INSTR', read_termination='\n', write_termination='\r\n')

# 3. Ask for identification
idn = instrument.query('*IDN?')
print(f"Device: {idn.strip()}")

# 4. Ask for a voltage measurement
voltage = instrument.query('MEAS:VOLT?')
print(f"Measured Voltage: {voltage.strip()} kV")

# 5. Check the trip status
trip_status = instrument.query('STAT:TRIP?')
print(f"Trip Status: {trip_status.strip()}")

# 6. Close the connection
instrument.close()