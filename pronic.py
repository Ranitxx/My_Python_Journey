n=int(input("Enter the number to  be checked: "))
c=0
for i  in range(1,n+1):
    if i*(i+1)==n:
        c=1
        break
if c==1:
    print("Pronic number")
else:
    print("Not pronic number")
        

    
    
#c = 0 → You start with c as 0. This means “I have not yet found that n is a pronic number.”

#The loop → You check every number i from 1 to n:

#If i * (i + 1) equals n, you’ve found that n is a pronic number.

#In that case, you set c = 1 to mark that you found it, and break to stop the loop.

#After the loop:

#If c became 1 → you print "Pronic number".

#If c stayed 0 → it means the condition was never true, so you print "Not pronic number".
