class GrandParent:
    def method1(self):
        self.a=100
        self.b=256
class Parent(GrandParent):
    def method2(self):
        self.method1()
        return self.a+self.b
class Child(Parent):
    def method3(self):
        res=self.method2()
        print(res)
        return self.a*self.b
obj=Child()
print(obj.method3())
