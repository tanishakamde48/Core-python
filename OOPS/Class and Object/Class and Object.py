class Employee:
  def details(self):
    self.name = "tanisha"
    self.age = 22
    self.skills = "DA"
    self.location = "nagpur"
    self.display()
  def display(self):
    print(f"name : {self.name}")
    print(f"age : {self.age}")
    print(f"skills : {self.skills}")
    print(f"location : {self.location}")
obj = Employee()