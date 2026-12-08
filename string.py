#here we gonna learn about string and it functions
str = input("Enter the string : ")
print("The string is : ", str)
a = int(input("Enter the place in your string that you have to print: "))
b = str[a]
print("The character at the place you entered is : ", b)

#slicing in string
print("Now we gonna learn slicing in string. It can be negative or positive")
s1 = int(input("Enter the starting place of your string : "))
s2 = int(input("Enter the ending place of your string : "))
c = str[s1:s2]
print("The sliced string is : ", c)
print("Now enter negative values for slicing")
s3 = int(input("Enter the starting place of your string : "))
s4 = int(input("Enter the ending place of your string : "))
d = str[s3:s4]
print("The sliced string is : ", d)


#string funtions
print("str.endsWith() function: ", str.endswith("ksh"))
print("str.startsWith() function: ", str.startswith("ksh"))
print("capitalize the string using str.capitalize() function: ", str.capitalize())
print("replace the string using str.replace() function: ", str.replace("ksh", "kshatriya"))
print("find the string using str.find() function: ", str.find("d"))  #returns the index of the first occurrence of the string
print("count the string using str.count() function", str.count("ksh"))  #returns the number of occurrences of the string
