Math = int(input("Enter your Math marks: "))
Science = int(input("Enter your Science marks: "))
English = int(input("Enter your English marks: "))  
Chemistry = int(input("Enter your Chemistry marks: "))
Biography = int(input("Enter your Biography marks: "))

average = (Math + Science + English + Chemistry + Biography) / 5

print("Your average marks is: ", average)

if average >= 90:
    print("Grade A")

elif average >= 70 and average <=79:
    print("Grade C")
elif average >= 60 and average <= 69:
    print("Grade D")
elif average >= 80:
    print("Grade B")     
else:
    print("Grade F")