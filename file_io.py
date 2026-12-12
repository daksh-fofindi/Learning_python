#here we gonna learn about file i/o
with open("practice.txt" , "w") as f:
    f.write("Hi everyone\n")
    f.write("We are learning file i/o \n")
    f.write("using python\n")
    f.write("Thank you\n very much")
    f.close()             #doesn't need in this with syntax type 
    
#replacinng words
with open("practice.txt", "r") as u:
    data = u.read()

new_data = data.replace("python", "java")
print(new_data)                             #does not chnaged the original file because data is stored in variable

word = input("Enter the word you have to find in the file: ")
#def check_word(word):                      #defining function
with open("practice.txt", "r") as ff:
    dataff = ff.read()
    if (dataff.find(word) != -1):
        print("Word is found")
    else:
        print("Word is not there")
#check_word(word)                           #call functon