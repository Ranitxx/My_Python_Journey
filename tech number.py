#tech  number
def tech_number(num):
    if num<1000 or num>100000:
        return False
    s=str(num)
    first_half=int(s[:2])
    second_half=int(s[2:])
    return (first_half+second_half)**2==num
    tech_numbers=[]
    for i in  range(1000,10000):
        if tech_number(i):
            tech_numbers.append(i)
        print("4 digits tech nubers are: ",tech_numbers)
