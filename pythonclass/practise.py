#1.a=input("enter the string: ")
#b=""
#b=a[:len(a)//2]
#c=""
#c=a[len(a)//2:]
#v="aieou"
#c1=0
#c2=0
#for i in b:
#    if i in v:
#        c1+=1
#for j in c:
#    if j in v:
#       c2+=1
#if c1==c2:
#    print("true")
#else:
#    print("false")
#2.a=list(map(int,input("enter the list: ").split()))
#b=[]
#count=0
#for i in a:
#    b.append(str(i))
#for j in b:
#    if j[0]==j[-1]:
#        count+=1    
#print(count)        
#3.a=list(map(int,input("enter the list: ").split()))
#for i in a:
#    count=0
#    for j in range(1,i+2):
#        if (i+1)%j==0:
#            count+=1
#    if count==2:
#        print(i)            
#4.a=input("enter the number: ")
#b=0
#for i in set(a):
#    count=0
#    for j in a:
#        if i==j:
#            count+=1
#    if count>=2:
#        b+=int(i)
#print(b)        
#5.a=list(map(int,input("enter the list: ").split()))
#b=[]
#for i in a:
#    count=0
#    for j in a:
#        if i==j:
#            count+=1
#    if count>=2:
#        b.append(i)
#print(b[1])        
#6.a=list(map(int,input("enter the list: ").split()))
#b=int(input("enter the number: "))
#i=1
#c=1
#count=0
#while i<(b+1):
#    c*=i
#    i+=1
#for j in a:
#   count+=1
#   if c == j:
#       print(count-1)
#7.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    for j in range(1,i+1):
#        print(j,end="")
#    print("")    
#8.a=int(input("enter the number: "))
#for i in range(a-1,0,-1):
#    for j in range(1,i+1):
#        print(j,end="")
#    print("")    
#9.a=int(input("enter the number: "))
#b=0
#for i in range(1,a+1):
#    b+=i
#    for j in range(1,i+1):
#        print(j,end="")
#    print(b,"")    
#10.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    for j in range(1,i+1):
#        print(' '*(a-i),j,"",end="")
#    print("")    
#11.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    for j in range(1,i+1):
#        print(j,end="")
#    print("+"*i,"")
#12.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    print("+"*i,i)       
#13.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    print("+"*i,end="")
#    for j in range(1,i+1):
#        print(j,end="")
#    print("")
#14.a=int(input("enter the nuber: "))
#for i in range(1,a+1):
#    for j in range(1,i+1):
#        print(chr(64+j),end="")
#    print("")         
#15.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    print(" "*(a-i),end="")
#    for j in range(1,i+1):
#        print(chr(64+j),"",end="")
#    print("")
#16.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    for j in range(1,i+1):
#        print(chr(64+j),end="")
#    for h in range(1,i+1):
#        print(h,end="")
#    print("")        
#17.a=int(input("enter the number: "))
#for i in range(1,a+1):
#    for j in range(1,i+1):
#        if i==1:
#            print(chr(64+j),end="")
#        elif i%2==0:
#            print(chr(96+j),end="")
#        else:
#            print(chr(64+j),end="")
#    print("")                
#18.def funct(a,b):
#    n=len(a)
#    b=b%n
#    print(a[-b:]+a[:-b])           
#a=list(map(int,input("enter the numbers: ").split()))   
#b=int(input("enter the number: ")) 
#funct(a,b)
#19.a=list(map(int,input("enter the numbers: ").split()))
#b=list(map(int,input("enter the numbers: ").split()))
#c=[]
#for i in a:
#    for j in b:
#        if j==i:
#            c.append(j)
#print(c)        
#20.a=list(map(int,input("enter the numbers: ").split()))
#b=[]
#for j in range(1,10):
#    b.append(j)
#for i in b:
#    if i not in a:
#        if i<=a[-1]:
#            print(i)
#21.def fun(c,d):
#    print(c*d)
#a=list(map(int,input("enter the number: ").split()))
#a.sort()
#c=a[-1]
#d=a[-2]
#fun(c,d)
#22.a=list(map(int,input("enter the input: ").split()))
#b=[]
#for i in a:
#    if i!=0:
#        b.append(i)
#for j in a:
#    if j ==0:
#       b.append(j)
#print(b)                 
x=int(input("enter the number").strip())
c=[]
while x>=1:
    x=x-1
    a, b=map(int,input("enter: ").split())
    c.append(a)
    c.append(b)
y=int(input("enter: "))
count=0
out=0
while y>=1:
    y=y-1
    d=int(input("enter: "))
    for i in c:
        count+=1
        if i==d:
            if c[count+1]==2:
                out+=5
            elif c[count+1]==1:
                out+=3
            elif c[count+1]==0:
                out-=3
            else:
                out-=6
print(out)    
          