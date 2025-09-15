#     FUNCTION
#function isn a block of staement which we have to define
#only defining function will do nothing.we have to call it to perform any action
#we may pass the arguments we call the function
#a function may or may not return the value
# example program
def display():
     print("helloworld")
display()     
def total(a,b):
     s=a+b
     return s
x=100     
y=200
s=total(x,y)
#print(s)
##########
def even(n):
     if n%2==0:
         return True
     else:
          return False    
flag=even(10)          
if(flag):
     print("this is yes")
else:
     print("this is not")     
### default parameter arguments
def num(a=100,b=100):
     s=a+b
     print("sum=", s)
x=100     
y=100
num(x,y)
########
#def show(x):

#     print(x)
#show([10,20,20,40])     
######3
def para(a,b,c):
     print(a)
     print(b)
     print(c)
para(10,20,30)     
## args
def ooop(a,b,*args):
     print(a)
     print(b)
     print(args)
ooop(10,20,30,40,50,60)     
## arbitary keyword argument
def oi(**key):
     print(key)
oi(a=10,b=20,name="moiz",age=16)     

     
