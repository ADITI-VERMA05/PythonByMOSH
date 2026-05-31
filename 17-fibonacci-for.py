num=int(input("enter a number: "))
n0=0
n1=1
sum=0
for i in range(0,num):
    print(sum, end=" ")
    n0=n1
    n1=sum
    sum=n0+n1