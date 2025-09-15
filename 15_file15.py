#import mymodule

#s=mymodule.num(10,20)
#print(s)
#print(mymodule.my_var)
#mymodule.show()
#from mymodule import num, my_var
#print(num(100,200))
#print(my_var)

import mymodule
import importlib
importlib.reload(mymodule)

import numpy
arr=numpy.array([10,20,30,40,50])
print(arr.sum())