class A:
  def m1(self):
    print("I am from class A")
class B(A):
  def m2(self):
    print("I am from class B ")
class C(B):
  def m3(self):
    print("I am from class C")
class D(B):
  def m4(self):
    print("I am from class D")
class E(C,D,B,A):
  def m4(self):
    print("I am from class E")
obj = E()

obj.m1()
obj.m2()
obj.m3()
obj.m4()