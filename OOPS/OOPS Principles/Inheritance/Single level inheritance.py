class Parent:
    def __init__(self):
        self.language=["Hindi","English","Marathi"]
        self.skills=["Python","ML","DL","POWERBI","MYSQL"]
        self.height="Tall height____"
        self.weight="50 tp 70 kg"
        self.hobbies=["Cricket","Foodball","Music","Chess"]
        self.PFeature()
    def PFeature(self):
        # self.height="short Height"
        print(f"Parent Language:{self.language}")
        print(f"Parent Skills:{self.skills}")
        print(f"Parent Height:{self.height}")
        print(f"Parent weight:{self.weight}")
        print(f"Parent hobbies:{self.hobbies}")
class Child(Parent):
    def CFeature(self):
        self.language=["Hindi","Marathi"]
        self.skills=["POWERBI","MYSQL"]
        self.height=self.height
        self.weight=self.weight
        self.hobbies=["Music","Chess"]
        self.display()

    def display(self):

        print("*"*50)
        print(f"Child Language:{self.language}")
        print(f"Child Skills:{self.skills}")
        print(f"Child height  : {self.height}")
        print(f"Child Weight:{self.weight}")
        print(f"Child Hobbie:{self.hobbies[-2]}")
Ch=Child()
Ch.CFeature()