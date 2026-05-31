# Point >> class
class Point:
#   x,y >>constructor
    def __init__(self, x, y):
        self.x=x
        self.y=y
#   method 1
    def move(self):
        print("move")        
#   method 2
    def draw(self):
        print("draw")
#   object 1    
point =Point(10,20)
print(point.x)
point.x = 11
print(point.x)
point.x = 12
print(point.x)