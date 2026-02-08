# Write a program to find the factorial of a number using a conditional statments

a=int(input("enter a number:"))
b=1
for i in range(1,a+1):
    print(i)
    b=i*b
print(b)
# Write a program to find the factorial of a number using a loop.
c=int(input("enter a number"))
if i>1 and i%2==0:
    print(f"not aprime number {c}")
elif i==2:
    print(f"not a prime number {c}")
    
else:
    print(f"prime number {c}")