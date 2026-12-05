#Converting user input

inp = input ('Enter Europe floor:')
usf = int(inp) + 1 # United States Floor
print ('US floor:', usf)

#Exercise 2.2: Write a program that uses input to prompt a user for their name and then welcomes them.
nzt = input ('Please enter your name: ')
print("Hello", nzt, "welcome to the board")

#Exercise 2.3: Write a program to prompt the user for hours and rate per hour to compute gross pay.
xh = input ("Enter Hours: ")
xr = input ("Enter Rate: ")
xp = float(xh) * float(xr)
print("Pay:", xp)

#Conditional Execution

x = 5
if x < 10 :
    print(x,' is smaller')
if x > 20 :
    print(x," is bigger")
print("Finish")

#Comparism Operators

x1 = 5
if x1==5 :
    print(x1,' is equals 5')
if x1 > 4 :
    print (x1,' is greater then 4')
if x1 < 6 : print (x1,' is less than 6')
if x1 <= 5 :
    print(x1,' is less than or Equals 5')
if x1 !=6 : 
    print(x1,' is not equal 6')

#Conditional statement
#Exercise 03.1: Rewrite your pay computation to give the employee 1.5 times the hourly rate for hours worked above 40 hours.
sh = input ("Enter Hours: ")
sr = input ("Enter Rate: ")
fh = float(sh)
fr = float(sr)
print (fh, ',', fr)
if fh > 40 :
    print('Overtime')
    reg = fr*fh
    otp = (fh-40.0)*(fr*0.5)
    xp = reg + otp
else:
   # print('Regular')
    xp = fh * fr
print("Pay:", xp)


sh = input("Enter New Hours: ")
sr = input("Enter New Rate: ")
try:
    fh = float(sh)
    fr = float(sr)
except :
    print("Error, please enter numeric input")
    quit()
print(fh,',', fr)
if fh > 40 :
    reg = fr * fh
    otp = (fh - 40.0) * (fr * 0.5)
    xp = reg + otp
else:
    xp = fh * fr
print("New Pay:",xp)



#.split() method
# A raw string from a CSV file
csv_line = "230.5,10.2,0.014"

# Split the string wherever there is a comma
data_points = csv_line.split(',')

print("Original string:", csv_line)
print("After splitting:", data_points)

# Now you can grab the voltage (index 0) and current (index 1)
voltage = data_points[0]
current = data_points[1]
timestamp = data_points[2]

print(f"Voltage: {voltage} V")
print(f"Current: {current} A")
print(f"Time: {timestamp} s")


