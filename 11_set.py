# sets
#sets are used to store multiple item in  a single variable sets are created using curly bracket
#sets are unordered,unchangeable and unindexed and duplicate value are not allowed
# set function
#add(), clear(), copy(),difference(),difference_update(),discard(),intersection(),intersection_update(),isdisjoint(),issubset(),issuperset(),pop(),remove(),syymetric_difference(),symmetric_difference_update(),union(),update()

# example program
#print(type(country_list))
#print(country_list)
country_list={"pakistan","india","USA"}
#for x in country_list:
    #print(x)
country_name=set(("pakistan","bangladesh","india"))    
#print("USA" not in country_name)
country_name.add("Japan")
print(country_name)
country_name.remove("india")
print(country_name)
country_name.pop()
print(country_name)

