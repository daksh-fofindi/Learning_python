#here we gonna learn about recursion

#count n down to 1
def countdown(n):
    if n==0 :
        print("Done counting")
        return 1
    else:
        print("The number is: ", n)
        countdown(n-1)
        
    return n

num = int(input("Enter the num you want to count down to: "))
countdown(num)


#sum on n natural numbers
def sum_n(numb):
    if numb<=1:
        return numb
    else:
        return numb + sum_n(numb-1)
    
numb1 = int(input("Enter the natural numbe to add: "))
print("The sum is: ", sum_n(numb1))           


#factorial calculation
def fact(no):
    if (no==0 or no==1):
        return 1
    else:
        factorial = no * fact(no - 1)
        return factorial

a = int(input("Enter the number for factorial !: "))
print("The factorial is: ", fact(a))


#power calculator
base = int(input("Enter the base for power: "))
power = int(input("Enter the power: "))

def power_fun(base, power):
    result = base**power
    return result

print("The result is: ", power_fun(base, power))


#fibonacci series 
inx = int(input("Enter the index to form series: "))

def fib(inx):
    if(inx <= 1):
        return inx
    else: 
        z = fib(inx - 1) + fib(inx - 2)
        return z

for i in range(inx + 1):
    print(fib(i), end = " ")
print("\n")


#to sum all num in input
ip = int(input("Enter the number: "))
def add(ip):
    if ip == 0 :
        return 0
    else:
        return (ip % 10) + add(ip//10)      #last digit is always 0.lastdigit and ip//10 will divide by 10 and discards decimal remainder shifting digits to right
    
print("The sum is: ", add(ip))  


#reversing the string
string = input("Enter the string: ")

def str_rev(string):
    if string == "" :
        return ""
    else:
        return str_rev(string[1: ]) + string[0]
    
print("The reversed string is: ", str_rev(string))