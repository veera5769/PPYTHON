#Write a Python program to check if a number is positive, negative, or zero.
a=int(input("enter a number:"))
if  a>0:
    print(f"its a posituve nuber{a}")
elif a<0:
    print(f"its a nagiteve value{a}")
else:
    print(f"ist a zero{a}")
#Write a program to find the largest of three numbers.
p=int(input("enter a number :"))
q=int(input("enter a number :"))
r=int(input("enter a number :"))
if p>=q and p>=r:
    print(f"{p}   p is largest number")
elif q>=p and q>=r:
    print(f"{q} q is a largest number")
else:
    print(f"{r} r is a largest number")