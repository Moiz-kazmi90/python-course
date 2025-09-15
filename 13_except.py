print("start your program")
x=10
y=20
try:
    if y < 10:
        print("if")
        z= x / y
    else:
        print("else")    
        z= x + y
except:        
    print("this is except ")
else:
    print("not else")    
finally:
    print("finally prepared")    
print("end")    

   