age=int(input("Enter your age"))
if age>=21:
    print("You are eligible for voting and participating in election")
elif age>=18 and age<21:
    print("you are eligible for voting")
else:
    print("you are not eligible for both")