names = {"Sia","Mia","Tia"}
print(names)
print(len(names))
print(type(names))
for x in names:
    print(x) 
if "Sia" in names:
    print("Sia is in the set")
names.add("Sia")
print(names)    
names_list = ["Ria", "Kia"]
names.update(names_list)
print(names)
names.remove("Ria")
print(names)
names.discard("Ria")#this fucntion will not throw an error if the value is not present in the set but remove fucntion will throw an error
print(names)
s1 = {'a','b','c'}
s2 = {'d','e','a'}
# print(s1,s2)
# s3 = s1.union(s2)
# print(s3)
# s1.update(s2)
# print(s1)
# #keep only duplicates while joining
# s1.intersection_update(s2)
# print(s1)
s1.symmetric_difference_update(s2)
print(s1)
