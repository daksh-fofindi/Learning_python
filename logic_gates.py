#in this code we learn about logic gates and their operations

a = bool(input("Enter the value of a (True/False): "))
b = bool(input("Enter the value of b (True/False): "))

#AND gate
AND =  a and b
#OR gate
OR = a or b
#NOT gate
ANOT = not a
BNOT = not b
#XOR gate
XOR = a != b
#XNOR gate
XNOR = a == b
#NAND gate
NAND = not (a and b)
#NOR gate
NOR = not (a or b)


#printing the results
print("The value of AND gate is:", AND)
print("The value of OR gate is:", OR)
print("The value of NOT gate for a is:", ANOT)
print("The value of NOT gate for b is:", BNOT)
print("The value of XOR gate is:", XOR)
print("The value of XNOR gate is:", XNOR)
print("The value of NAND gate is:", NAND)
print("The value of NOR gate is:", NOR)
