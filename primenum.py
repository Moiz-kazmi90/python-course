### prime number function
def check_num(n):
   i=2
   is_prime=True
   while i<n:
      if  n%i==0:
            is_prime=False
            break
    
      i=i+1
   return is_prime

n=int(input("enter your name"))
flag=check_num(n)
if flag:
    print("yes is prime")    
else:
    print("yes is not prime")
flag=check_num(100)
if flag:
    print("yes is prime")    
else:
    print("yes is not prime")
