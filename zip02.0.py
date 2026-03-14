price=[100,200,300]
quantity=[2,1,4]
total_cost=[]
for p,q in  zip(price,quantity):
    total_cost.append(p*q)
print(total_cost)
