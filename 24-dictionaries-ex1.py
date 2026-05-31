# dictionary >> bunch of key value pairs
customer={
    "name":"john cena",
    "age":30,
    "age":40,
    "is_verified":True
}
#add>>change and print 
print(customer["name"])
customer["class"]="1st"
print(customer["class"])
customer["name"]="jack smith"
print(customer["name"])
#get method
print(customer.get("age"))
print(customer.get("birthdate","jan 1 1980"))  #default value
#key errors
print(customer["Name"])
print(customer["birthdate"])