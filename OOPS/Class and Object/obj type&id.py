class DA36:
    def Message(self):
        self.msg="You  are amazing!"
        return f"{self.msg}",
        f"self Type:{type(self)}",
        f"self Address:{id(self)}"
obj=DA36()
res=obj.Message()
print(res)
print(f"Object Type:{type(obj)}")
print(f"Object Address:{id(obj)}")