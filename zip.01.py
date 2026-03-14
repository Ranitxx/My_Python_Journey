names=["Rio","Leo","Mio","Dio"]
marks=[77,87,91,54]
result=[]
for names,marks in zip(names,marks):
    if marks>=80:
        grade="A"
    elif marks>=60:
        grade="B"
    else:
        grade="C"
    result.append(f"{names} : {grade}")
print(result)





