#x=coordinates[0]
#y=coordinates[1]  >> x,y,z=coordinate
#z=coordinates[2]

#unacking of coordinates(tuple) to variables >> x,y,z
coordinates=(1,2,3)
x,y,z=coordinates
a=coordinates[0]*coordinates[1]*coordinates[2]
print(a)

#unacking of coordinates[list] to variables >> x,y,z
list1=[1,2,3]
x,y,z=list1
k=list1[0]*list1[1]*list1[2]
print(k)