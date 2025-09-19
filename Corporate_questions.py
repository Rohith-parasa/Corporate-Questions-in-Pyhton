
#cube of numbers between n-m
n=int(input("enter the first number :"))
m=int(input("enter the second number: "))
if n>m:
    print(0)
else:
    sum=0
    for i in range(n,m+1):
        sum+=i**3
    print(sum)


#product of all numbers between n-m
n=int(input("enter the first number :"))
m=int(input("enter the second number: "))
if n>m:
    print(0)
else:
    sum=0
    for i in range(n,m+1):
        sum+=i*i
    print(sum)


#product of all even numbers from n-m
n=int(input("enter the first number :"))
m=int(input("enter the second number: "))
if n>m:
    print(0)
else:
    sum=0
    for i in range(n,m+1):
            if i%2==0:
                sum+=i*i
    print(sum)


#product of all odd  numbers from n-m
n=int(input("enter the first number :"))
m=int(input("enter the second number: "))
if n>m:
    print(0)
else:
    sum=0
    for i in range(n,m+1):
            if i%2!=0:
                sum+=i*i
    print(sum)


#factorial of a number
n=int(input("enter the first number :"))
sum=1
for i in range(1,n+1):
  sum*=i
   
print(sum)


     
