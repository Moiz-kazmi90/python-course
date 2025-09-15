# list
#why we use list
# list are used to store multiple item in a single variable list are created using square brackets
# to start 
# EXAMPLE
#print(Fruit_list)
#print(type(Fruit_list))
#print(Fruit_list[1])
#print(Fruit_list[1:3])
#print(len(Fruit_list))
# another method
#marks=["120","23"345,"45","65","50"]
#mark=list(("120","32","345","67","89"))
# print(mark)
#print("mango" in Fruit_list)

# update
Fruit_list=["apple","orange","mango","banana"]
Fruit_list[1]="banana"
#print(Fruit_list)
# addd
Fruit_list.append("water millon")
#print(Fruit_list)
Fruit_list.insert(2,"pine apple")
#print(Fruit_list)
Fruit_list.pop(2)
#print(Fruit_list)
# delete
del Fruit_list[2]
#print(Fruit_list)
test_list=["moiz","kazmi",12,120,Fruit_list]
#print(test_list)
marks=[200,200,499,345,356]
max=marks[0]
for m in marks:
    if m>max:
        max=m
print(m)

#list compression
#even=[]
#marks=[20,30,30,50,60,70]
#for n in marks:
  #  if n % 2==0:
 #       even.append(n)
#print(even)

#newlist
numbers=[20,30,40,50,60,70]
even=[m for m in numbers if m % 2 ==0 ]
#print(even)
print(Fruit_list*10)



