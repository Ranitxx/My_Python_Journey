#MERGE DICTIONARIES
dict1={}
n1=int(input("Enter the number of elements for the  first  dictionary: "))
for _ in  range(n1):
    key=input("Enter the key:")
    value=input(f"Enter the value for  {key}:")
    dict1[key]=value
dict2={}
n2=int(input("Enter the number of elements for the  second  dictionary: "))
for _ in  range(n2):
    key=input("Enter the key:")
    value=input(f"Enter the value for  {key}:")
    dict2[key]=value
merged_dict={**dict1,**dict2}
print("Merged dictionary:",merged_dict)
    
