print("---------------------PYTHON_ATM---------------------")
pin=1234
balance=10000
card=input("insert your card: ")
if card=="yes":
    user_pin=int(input("enter your pin: "))
    if user_pin!=pin:
        print("wrong pin")
    else:
        print("welcome to your account")
        user2=input("choose any one[withdraw],[checkbalance]: ")
        if user2=="withdraw":
            withdraw=int(input("enter the amount: "))
            if withdraw>balance:
                print("insufficient balance")
            else:
                balance=balance-withdraw
                print("Transection Sucessfull")
                print("your balance is: ",balance)
        elif user2=="checkbalance":
            print("your balance is: ",balance)
    print("thank you!")