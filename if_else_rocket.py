#here we gonna test rocket apogee from threshold value anf if altitude is below 10m of apogee then fire the parachute

apogee = float(input("Enter the apogee value in meters : "))
altitude = float(input("Enter the current altitude in meters : "))
threshold = float(input("Enter the threshold value in meters : "))
ignition = apogee - threshold

if (altitude <= ignition):
    print("Fire the parachute pyro charge")
elif (apogee > altitude > ignition):
    print("Wait for rocket to go down below ignition altitude")
else:
    print("Rocket is still ascending, wait for apogee to be reached")