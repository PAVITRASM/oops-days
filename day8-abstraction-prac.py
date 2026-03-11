from abc import ABC,abstractmethod

class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    
class B(A):
    def method1(self):
        print("I am in class B")
    def method2(self):
        print("method2")

obj=B()
obj.method1()

#SYNTAX

# from abc import ABC,abstractmethod

# class A(ABC):
#     @abstractmethod
#     def abs_method(self):
#         pass
#     #concrete method
#     def concrete_method(self):
#         # implementation

# class B(A):
#     def abs_method1(self):
#         # implementation