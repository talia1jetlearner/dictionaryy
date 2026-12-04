#dictionary is a data structure that stores the data with key values, and each key value is unique
d1={"name":"Talia","age":14,"marks":80.5,"country":"uk","contact":1423,"subject":["biology","maths","english","art"]}
print(d1)
for i in d1:
    print(str(i)+":"+ str(d1[i]))

#d1.items() is to print both, d1.values() is to only print values, and d1.keys() is to only print keys

print(d1["name"])
print(d1["contact"])