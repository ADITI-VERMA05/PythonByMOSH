# Person >> class
class Person:
#   -name >> attribute
    def __init__(self,name):
        self.name=name
#   -talk() >> method
    def talk(self):
        print("talk")
#   -intro() >> method
    def intro(self):
        print(f"Hi! I am {self.name}")
        
#   -object 1      
john=Person("john Smith")
print(john.name)
john.talk()
john.intro()

#   -object 2
bob = Person("Bob Smith")
bob.intro()