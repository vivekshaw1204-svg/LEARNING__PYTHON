age = int(input("Enter age of Person : "))

if age <= 10:
    print ("The person is Child")
elif age >10 and age <= 20 :
    print (" The person is Teenage")
elif age > 20 and age <= 30:
    print(" The person is Young")
elif age > 30 and age <= 50:
    print("The person is Adult")
else:
    print("The person is old")