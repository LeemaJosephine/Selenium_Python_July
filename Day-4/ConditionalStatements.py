age = 10

print("Simple if")
if age >= 18:
    print("Eligible to vote")

print("Outside the if block")
print("End of program")

print("__________________________")

print("if-else")

if age >= 18:
    print("Eligible to vote")
else:
    print("Not eligible to vote")

print("____________________________")

print("if-elif-else statement")

marks = 40

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")

print("____________________________")

print("Nested if")

age = 10
citizen = True

if age >= 18:
    if citizen:
        print("Eligible to vote")
    else:
        print("Not eligible to vote")
else:
    print("Minor")