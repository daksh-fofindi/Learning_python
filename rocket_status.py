#in this code we gonna learn about rocket status and its parameters and decide wherther to launch the rocket or not

#taking input from the user
bat_vol = float(input("Enter the onboard battery voltage in volts : "))
temp = float(input("Enter the onboard temperature in degree celsius : "))
wind = float(input("Enter the onboard wind speed in m/s : "))
imu = int(input("Enter the onboard IMU status (1 for working, 0 for not working) : "))
baro = int(input("Enter the onboard barometer status (1 for working, 0 for not working) : "))

#doing the calculations
bat_per = (bat_vol/12)*100

#stats
if(bat_per <=20):
    print("Battery voltage is too low cannot launch")
    print("Battery voltage is:", bat_per,"%")
elif(20<bat_per<50):
    print("Battery voltage is low, check the battery before launch")
    print("Battery voltage is:", bat_per,"%")
else:
    print("Battery voltage is good to launch")
    print("Battery voltage is:", bat_per,"%")
    
print("The sensor status of barometer is: ", baro , "and IMU status is: ", imu)
print("Checking the onboard temperature and wind speed for launch conditions")
if (10 <= temp <= 60):
    print("Temperature is good to launch")
else:
    print("Temperature is not good to launch")
if (wind <= 10):
    print("Wind speed is good to launch")
else: 
    print("Wind speed is not good to launch")
