print("PHYSICS FORMULA CALCULATOR")
print("--------------------------")
print("1. Speed = Distance / Time")
print("2. Force = Mass * Acceleration")
print("3. Kinetic Energy = 1/2 * Mass * Velocity^2")
print("4. Pressure = Force / Area")
print("5. Voltage (Ohm's Law) = Current * Resistance")

choice = int(input("Choose a formula (1-5):"))

if choice ==  1:
    distance =  float(input("Enter distance (meters):"))
    time = float(input("Enter time (seconds):"))
    speed= distance / time
    print("Speed =", speed, "m/s")

elif choice == 2:
    mass = float(input("Enter mass (kg): "))
    acceleration = float(input("Enter acceleration (m/s^2):"))
    force = mass * acceleration
    print("Force =",force, "Newtons")

elif choice == 3:
    mass = float(input("Enter mass (kg): "))
    velocity = float(input("Enter velocity (m/s):"))
    Kinetic_energy = 0.5 * mass * velocity ** 2
    print("Kinetic Energy =" , Kinetic_energy, "joules" )

elif choice == 4:
     force = float(input("Enter force (Newtons):"))
     area = float(input("Enter area (m^2):"))
     pressure = force /area
     print("Pressure =", pressure, "Pascals")
elif choice == 5:
    current = float(input("Enter current (Amperes):"))
    resistance = float(input("Enter resistance (Ohms):"))
    voltage = current * resistance
    print("Voltage =", voltage, "volts")
else:
    print("Invalid choice! Please select a number between 1-5.")









