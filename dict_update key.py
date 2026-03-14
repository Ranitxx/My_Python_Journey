#UPDATE A  VALUE
info={}
n=int(input("Enter the number of entries:"))
for _ in range(n):
    key=input("Enter key:")
    value=input(f"Enter the value of {key}:")
    info[key]=value
update_key=input(f"Enter the key to update: ")
update_value=input(f"Enter the new value for {update_key}:")
print("Before update:",info)
info[update_key]=update_value
print("After update:",info)



