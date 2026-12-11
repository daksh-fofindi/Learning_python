#here we gonna look into basic example of while loop


#first loop
i = 1
print("The countup value:")
while i <= 100 :
    print(i)
    i += 1

#secong loop
j = 100
print("The countdown value:")
while j >= 1 :
    print(j)
    j -= 1
    
#3rd loop
k = 1
print("The power series is:")
while k <= 10:
    print(k**2)
    k += 1

#4th loop to make table
x = 1
n = int(input("Enter the value of n(table): "))
while x <= 10 :
    print(n, " X ", x, " = ", x*n)
    x += 1

#search num x in the following tuple
tup1 = (1, 4, 9, 16, 25, 36, 49, 64, 81, 100)
inx = 0
a = int(input("Enter the element you want to found in the tuple: "))
while inx < len(tup1):
    if(tup1[inx] == a):
        print("The matching element is on index: ", inx)
        break
    else:
        print("Element not there in tuple")
    inx +=1

   





