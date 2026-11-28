#in dictionary we use curly bracket pairs
phones = {"John" : 985776,
          "Ria" : 465784,
          "Joy" : 123546
          }
# print(phones)
# print(type(phones))
# print(len(phones))
# print(phones["John"])
# print(phones.get("John"))
# print(phones.keys())
#update value in dictionary
phones["John"] = 978575
print(phones)
#add eleements in the dictionary
phones["Joy"] = 234567
print(phones)

more_phones = {
    "Kia" : 234567
}
phones.update(more_phones)
print(phones)

#remvoe elements in a dict
phones.pop("John")
print(phones)
phones.popitem()#remvoe the alst added item
print(phones)
phones.clear()#this will empty the dict
print(phones)
#printing elements of a dict
for x,y in phones.items():
    print(x,y)
#nested dictionary
phones = {
     "Area1" : {
         "x" : 0,
         "y" : 1,
         "z" : 2
     },
     "Area2" : {
         "a" : 3,
         "b" : 4,
         "c" : 5
     }
 }
print(phones["Area1"]["y"])
print(phones["Area2"]["c"])