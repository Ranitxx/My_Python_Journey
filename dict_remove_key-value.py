#REMOVE KEY-VALUE PAIR
data={}
n=int(input("Enter the number of key-value pair:"))
for _ in range(n):
    key=input("Enter the key: ")
    value=input(f"Enter the value for {key}:")
    data[key]=value
remove_key=input("Enter the key  to remove: ")
data.pop(remove_key,None)
print("Updated dictionary:",data)

