list_1=list(map(int,input("Enter numbers: ").split()))
list_2=list(map(int,input("Enter numbers: ").split()))
if len(list_1)==len(list_2):
    sum_list=list(map(lambda x,y:x+y,list_1,list_2))
    print("Sum of elements: ",sum_list)
else:
    print("Error")
