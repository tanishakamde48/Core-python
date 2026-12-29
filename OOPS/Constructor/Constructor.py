class ABC:
    def mymethod(self):
        print("This method will be called whenever we associate it with object!!!")
    def __init__(self):
        print("This method will be invoked once we create object!!")

obj=ABC()
obj.mymethod()