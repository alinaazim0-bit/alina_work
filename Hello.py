print("hello World")
a=int(input("enter first number:"))
b=int(input("enter the second number:"))
print(f"add:{a}+{b}={a+b}")
print(f"sub:{a}-{b}={a-b}")
print(f"multipy:{a}*{b}={a*b}")
print(f"divide:{a}/{b}={a/b}")
print(f"floor division:{a}//{b}={a//b}")
print(f"modulus:{a}%{b}={a%b}")


n=int(input("Enter the number:"))
if n>0:
    print("number is positive")
elif n==0:
    print("number is zero")
else:
    print("number is negative")




# To chech if the no. is prime or not using while loop.
factor=0
num=int(input("Enter the number :"))
i=1
while i<=num:
     if num%i==0:
         factor+1
     if factor==2:
         print("number is prime")
     else:
         print("number is not prime")



#take 2 number as an input and print its HCF.

x=int(input("Enter the first number:"))
y=int(input("Enter te second number"))
Hcf=1
for i in range(1,min(x,y)+1):
    if((x%i==0)and(y%i==0)):
        Hcf=i
print("the HCF is",Hcf)




# wap to calculate the fibonacci sequence till n term(n should be taken from the user)
n=int(input("enter the number of terms:"))
a=0
b=1
for i in range(n-1):
    c=a+b
    print(c)
    a=b 
    b=c