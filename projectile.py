#here in this code we learn about projectile motion(mathematical operations)
import math

print("-------Projectile motion parameters calculate-------")

#take input from the user
velocity = float(input("Enter velocity in m/s : "))
angle = int(input("Enter the angle is degrees : "))

#calculationg parameters
g = 9.81
H = ((velocity**2)*((math.sin(angle))**2))/(2*g)
T = (2*velocity*(math.sin(angle)))/(2*g)
R = ((velocity**2)*(math.sin(2*velocity)))/g

#printing the results
print("The value of calculations are as below :")
print("The value of H:", H)
print("The value of T:", T)
print("The value of R:", R)