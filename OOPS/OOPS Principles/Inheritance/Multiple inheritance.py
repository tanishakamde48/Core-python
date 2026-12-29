class P1:
    def m1(self):
        print("I am from Parent-1")
class P2:
    def m2(self):
        print("I am from Parent-2")
class P3:
    def m3(self):
        print("I am from Parent-3")

class C(P1,P2,P3):
    def Main(self):
        self.m1()
        self.m2()
        self.m3()
obj=C()
obj.Main()