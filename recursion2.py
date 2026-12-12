#in this code we will learn more advance code of recursion

def sum_n(n):
    if n == 0 :
        return n
    else:
        sum = n + sum_n(n-1)
        return sum
    
def rev_num(s):
    if s == "" :
        return ""
    else:
        revs = rev_num(s[1: ]) + s[0]
    return revs

num = []
def large_digi(num):
    li = [int(ch) for ch in num]
    if num == [] :
        return None
    
    if len(num) == 1 :
        return num[0]
    
    max_rest =  large_digi(num[1: ])
    if num[0] > max_rest :
        return num[0]
    else:
        return max_rest
        
    
n = int(input("Enter the number to add n sum: "))
print("The sum is: ", sum_n(n))

s = input("Enter the number to reverse: ")
print("Reverse is: ", rev_num(s))

num = list(input("Enter the number to find large digit: "))
print("The largest number is: ", large_digi(num))