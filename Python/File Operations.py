# 1) read function
f = open("sample.txt" , "r")
data = f.read()
print(data)
f.close()

print ("----------")

# 2) readline function
f = open("sample.txt" , "r")
data = f.readline()
print(data)
f.close()

print ("--------")

# 3) write function
f = open("sample1.txt" , "w")
f.write("I am Omraj Kamble \n Learning AIML")
f.close()

