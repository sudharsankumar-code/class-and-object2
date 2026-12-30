class student:
    def __init__(self):
        self.name=input("Enter the name:")
        self.roll_number=int(input("Enter your roll number:"))
        self.age=int(input("Enter the age:"))
        self.department=input("Enter the department:")
        self.phone_number=int(input("Enter your phone number:"))

    def display(self):
        print("===========student details=============")
        print("Name:",self.name)
        print("Roll number:",self.roll_number)
        print("Age:",self.age)
        print("Department:",self.department)
        print("Phone Number:",self.phone_number)
        print("=======================================")


s1=student()
s1.display()
