class A:
    a=22
class B(A):
    b=33
class c(B):
    c=44
obj =c()
print(obj.a)
print(obj.b)
print(obj.c)

