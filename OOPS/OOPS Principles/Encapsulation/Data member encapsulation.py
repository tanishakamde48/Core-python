class BANK:
    def Details(self):
        self.accno=55145411
        self.bname="HDFC"
        self.__PIN=5525
        self.__passcode=678892
        self.display()
    def display(self):
        print(self.accno)
        print(self.bname)
        print(self.PIN)
        print(self.passcode)

b=BANK()
b.Details()

print("Bank Name:",b.bname)
print("PIN:",b.__PIN)
print("Passcode:",b.__passcode)