# position of arguments matter
def greet_user(first_name,last_name):
    print(f'Hi {first_name} {last_name}!')
    print("Welcome abroad")
print("start")
#positional arguments
greet_user("smith","john")
#keyword arguments
greet_user(last_name="smith",first_name="john")
print("stop")
#keyword arguments
#In fun. with more than one arguments>>keyword argument should not be defined first.
greet_user("smith",last_name="john")
# ERROR
# greet_user("smith",first_name="john")
# greet_user(last_name="smith","john")
# greet_user(first_name="smith","john")
# eg. total_cost(50,5,0.1)
def total_cost(total,ship,discount):
    Total_cost=(int(total)+int(ship))-(int(discount))*(int(total)/100)
    print(Total_cost)
total_cost(total=50,ship=5,discount=0.1)