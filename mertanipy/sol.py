def sol(a,q,n,s):
    if s<n:
        s = s+1
        a= a*q 
        print(a)
        sol(a,q,n,s)
    else:
        print("Eredmény:",a)
elso= int(input("Add meg az első számot:"))        
a= int(input("Add meg kociensét:"))        
n= int(input("Hanydik elem:"))
sol(elso,a,n,1)        