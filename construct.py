class A:
    a=33
    def __init__(self,c,d):
        self.c=c
        self.d=d
        print(" Test Constructor")
    def m(self,n):
        print(self.c+self.d)
        print(n)
obj=A(9,8)
obj.m("Test")
