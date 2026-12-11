#in this code we gonna learn basic function to find even and odd

#function
def even_odd(num):
    if((num % 2) == 0):
        print("The given number is Even")
    else:
        print("The given number is odd")
    
    return True


#taking input and calling function
a = int(input("Enter the first number to check even or odd: "))
even_odd(a)

b = int(input("Enter the second number to check even or odd: "))
even_odd(b)

c = int(input("Enter the third number to check even or odd: "))
even_odd(c)