#create file

file=open("hello.txt","x")
print("file created")
file.close()

#write>>"w">>replace the pre-existing data

file = open("hello.txt", "w")
file.write("hello! world")
file.close()

#append>>"a">>will add new data to pre existing data

file=open("hello.txt","a")
file.write("""
it'z the mani
i am 20 yrs old
i live in kurukshetra""")
file.close()

#read file

file=open("hello.txt","r")
print(file.read())
file.close()

#readline in a file

file=open("hello.txt","r")
print(file.readline(3)) #read first 3 characters of first line
file.close()
file=open("hello.txt","r")
print(file.readline()) #read first line
file.close()

#readlines of file

file=open("hello.txt","r")
print(file.readlines())
file.close()