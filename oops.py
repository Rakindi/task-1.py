class Calculator:
    def add(self,a,b):
        print(a+b)
    def sub(self,a,b):
        print(a-b)
    def mul(self,a,b):
        print(a*b)
    def div(self,a,b):
        print(a/b)
    def mod(self,a,b):
        print(self,a,b)
    def floor(self,a,b):
        print(self,a,b)
    def exp(self,a,b):
        print(a**b)
c1=Calculator()
c2=Calculator()
c1.add(20,32)
c1.sub(14,3)
c1.mul(22,13)
c1.div(12,33)
c2.mod(12,13)
c2.floor(10,40)
c2.exp(6,3)
c1.model_num=101
print(c1.model_num)
c1.made_in="India"
print(c1.made_in)
c2.color="Black"
print(c2.color)
c2.discount=50
print(c2.discount)
