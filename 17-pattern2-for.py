#for rows
for i in range(5):
    #for columns
    for j in range(4,i-1,-1):
        print("*",end=' ')
    print()
#for rows
for i in range(4,-1,-1):
    #for columns
    for j in range(i+1):
        print("*",end=' ')
    print()