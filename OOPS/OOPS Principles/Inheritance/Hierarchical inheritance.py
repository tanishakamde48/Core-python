class Parent:
    def method1(self):
        print("I am From Parent class (Method-1)")
class Child1(Parent):
    def method2(self):
        print("I am From Child-1 class (Method-2)")
class Child2(Parent):
    def method3(self):
        print("I am from Child-2 class (Method-3)")
class Child3(Parent):
    def method4(self):
        print("I am from Child-3 class (Method-4)")

obj1=Child1()
obj2=Child2()
obj3=Child3()

obj1.method2()
obj1.method1()