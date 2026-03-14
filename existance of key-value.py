#CHECK KEY EXISTENCE
exist={}
n=int(input("Enter the number of key  value pair: "))
for _ in range (n):
    item=input("Enter the name of item: ")
    quantity=int(input(f"Enter the quantity  of the {item}:"))
    exist[item]=quantity
check_item=input("Enter the item name to check:")
if check_item in exist:
    print(f"{check_item} exist in the dictionary.")
else:
    print(f"{check_item} does not exist  in  the dictionary.")
    
    
