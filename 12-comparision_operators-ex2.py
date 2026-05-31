name=input("enter your name: ")
length=len(name)
if length<3:
    print("name must be atleast 3 characters long.")
elif length>50:
    print("name must be a maximum of 50 characters")
else:
    print("name looks good!")