# write in file using with()function
with open ('Coding txt','w') as file:
    file.write("Hi I'm Penguin I'm 1 years old")
file.close()

# split file intothe words
with open ('Coding txt','r') as file:
    data = file.readlines()
    print("Words in this file are.....")
for line in data:
    word = line.split()
print(word)
file.close()    