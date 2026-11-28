colours = ("red","yellow","green")
fruit = ("apple")
print  (type(fruit))
print(type(fruit))
print(len(colours))
print(colours[1])
print(colours[-1])
print(colours[1:3])
print(colours[-2:])
if "green" in colours:
    print("Green is part of tuple")
    for i in colours:
        print(i)
more_colours = ("blue","brown")
colours = colours + more_colours
print(colours)