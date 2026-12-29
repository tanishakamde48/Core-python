class Employee:
    def detail(self): # instance method
        self.name="Nishant"
        self.age=22
        self.skill="DA"
        self.location="Nagpur"
    def display(self):
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Skill : {self.skill}")
        print(f"Location : {self.location}")

emp=Employee()
emp.detail()
emp.display()