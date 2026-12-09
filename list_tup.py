"""
#in this code we gonna learn about list and tuples 
alti = list(map(int, input("Enter the values of altitude separated by space: ").split()))

#printing values
first_alti = alti[0]
last_alti = alti[len(alti)-1]
print("The first value of altitude is: ", first_alti , "m")
print("The last value of altitude is: ", last_alti , "m")
max_alti = max(alti)
min_alti = min(alti)
print("The maximum value of altitude is: ", max_alti , "m")
print("The minimum value of altitude is: ", min_alti , "m")
avg_alti = sum(alti)/len(alti)
print("The average value of altitude is: ", avg_alti , "m")
alti.append(1000)
print("The updated list of altitude is with append added 1000: ", alti )
alti.pop(0)
print("The updated list of altitude is with pop removed first value: ", alti )
alti.sort(reverse=True)
print("The updated list of altitude is with sort in descending order: ", alti )


##Tuples
print("Now we enter tuple values but keep in mind the order is: \n1. Rocket mass(kg), 2.Engine thrust(N), 3.Burn duration(s), 4.Battery voltage(V)")
rocket_data = tuple(map(float, input("Enter the values of rocket parameters separated by space: ").split()))
print("The rocket mass is: ", rocket_data[0], "kg")
print("The engine thrust is: ", rocket_data[1], "N")
print("The burn duration is: ", rocket_data[2], "s")
print("The battery voltage is: ", rocket_data[3], "V")
weight = rocket_data[0]*9.81
print("The weight of the rocket is: ", weight, "N")
"""

#check if list is pelindrome or not
p_list = list(map(int, input("Enter the list to check if list is pelindrome or not: ").split()))
rp_list = p_list.copy()
rp_list.reverse()
print("The reverse list is:", rp_list)

if(p_list == rp_list):
    print("The given list is pelindrome")
    
else:
    print("The given list is not pelindrome")
    