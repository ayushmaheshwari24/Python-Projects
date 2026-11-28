
size = int(input("No of elements: "))
arr = []
for i in range(size):
     number = int(input(f"Enter element{i+1}:"))
     arr.append(number)
pos_del = int(input("Enter the position to delete"))
index_to_delete = pos_del - 1
if index_to_delete < 0 or index_to_delete >= len(arr):
    print("Invalid position")
else:
    arr.pop(index_to_delete)
    print("the required array after deleting the index value is - ",arr)
