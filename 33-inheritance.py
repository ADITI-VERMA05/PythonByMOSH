# class Dog:
#     def walk(self):
#         print("walk")
# class cat:
#     def walk(self):
#         print("walk")        

class Mamals:
    def walk(self):
        print("walk") 
        
class Dog(Mamals):
    def bark(self):
        print("bark")
    
class Cat(Mamals):
    def be_annoying(self):
        print("annoying")
        
class Cow(Mamals):
    pass          #python don't support empty class so to get rid of it we use "pass"


dog1=Dog()
dog1.walk()
dog1.bark()
cow1=Cow()
cow1.walk()
cat1=Cat()
cat1.walk()
Cat.be_annoying()