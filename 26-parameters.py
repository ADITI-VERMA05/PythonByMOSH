def greet_user(first_name,last_name):
    print(f'Hi {first_name} {last_name}!')
    print("Welcome abroad")
print("start")
greet_user("john","smith")
#TypeError: greet_user() missing 1 required positional argument: 'last_name'
greet_user("john")
#TypeError: greet_user() takes 2 positional arguments but 3 were given
greet_user("john","jack","smith")
print("finish")