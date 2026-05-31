class point:
    def move(self):
        print("move")
        
    def draw(self):
        print("draw")
#object
point1 = point()
#attribute of object
point1.x=10
point1.y=20
print(point1.x)
point1.draw()
#AttributeError: 'point' object has no attribute 'x'
point2 = point()
print(point2.x)