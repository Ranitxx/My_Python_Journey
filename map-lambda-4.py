list_1=list(map(int,input("Enter numbers: ").split()))
list_2=list(map(int,input("Enter numbers: ").split()))
if len(list_1)==len(list_2):
    max_list=[max(x,y) for  x,y in  zip(list_1,list_2)]
    print("List of larger values: ",max_list)
else:
    print("Error")
