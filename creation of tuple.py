#creating a tuple
print("Create  a tuple")
cities=[]
for i in range(5):
    city=input("Enter the name of tghe city: ")
    cities.append(city)
cities_tuple=tuple(cities)
print("Tuple of cities:",cities_tuple)
