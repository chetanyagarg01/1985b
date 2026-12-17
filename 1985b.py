t=int(input())
for i in range (t): 
    n=int(input()) 
    k=0
    s=0
    m=0
    o=0
    for x in range (2,n+1):
        k=n//x
        s=k*(k+1)*x/2
        if s>m: 
            m=s 
            o=x
    print (o) 


