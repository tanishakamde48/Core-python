class Employee:
    @classmethod
    def comval(cls): # classmethod
        cls.location="Nagpur"

    def detail(self): # instance method
        self.name=input("Enter the name:")
        self.age=int(input("Enter your Age:"))
        self.skill=input("Enter your skill")

        self.display()
    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Skill : {self.skill}")
        print(f"Location : {Employee.location}")
    @staticmethod
    def Message():
        print("-----------Welcome to our home---------")

Employee.comval()
Employee.Message()
emp1=Employee() # Object-1
emp1.detail()
emp1.Message()
print("*"*50)
emp2=Employee()# Object-2
emp2.detail()
print("*"*50)
emp3=Employee()# Object-3
emp3.detail()