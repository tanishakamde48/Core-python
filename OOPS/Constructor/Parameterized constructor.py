class Addition:
    def __init__(self,a,b): # parameterized constructor
        self.a=a
        self.b=b
        self.c=self.a+self.b
        print(self.c)
obj=Addition(12,22)