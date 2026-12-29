class BANK:
    def Details(self):
        self.accno=55145411
        self.bname="HDFC"
    def __confidential(self):
        self.PIN=5525
        self.passcode=678892
        self.display()
    def display(self):
        print(self.accno)
        print(self.bname)
        print(self.PIN)
        print(self.passcode)

b=BANK()
b.Details()
b.__confidential()