num=[1,2,3,4,5]
def calculation(x):
    if x%2==0:
        return x**2
    else:
        return x**3
result=list(map(calculation,num))
print(result)

OR

num=[1,2,3,4,5]
result=list(map(lambda x:x*x if x%2==0 else x*x*x,num))
print(result)

