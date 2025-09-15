# dictionaries
#are used to store data in key value pairs. we can create the dictionary using curly brackets, and have a key and values
# contain any type of data type like int,float,list,tuple,set,list,boolean etc
#we cannot refer to an dictionary item by using an index
#ordered, changeable but duplicate item are not allowed
# dictionaries function
#clear(),copy(),get(),items(),keys(),fromkeys(),pop(),popitem(),setdefault(),update(),values()

# example program
person={
    'name':"moiz",
    "age":16,
    "salary":500000,
    "skills":"webdevelo[per,programmer,game_developer"
}
#print(person)
#print(person.get("name"))
#print(person["name"])
#print(len(person))
country=dict({
    "name":"Pakistan",
    "population": 20000000,
    "capital":"karachi"
})
#print(country)
#pkeys=country.values()
#for x in pkeys:
   # print(pkeys)
#print(country.item)   
person["age"]=17
person["salary"]=100000000
print(person)
person.pop("age")
print(person)




