size  = int(input("Enter the size of array:-"))
arr = [ ]
for i in range(size):
    element = input(f"Enter element{i+1}:")
    arr.append(element)
count = 0
duplicates = 0
for i in range(size):
    for j in range(i+1,size):
        if arr[i] == arr[j]:
            count += 1
            break
if count > 0:
                print("the number of duplicates is - ",count)
else:
                print("there is no duplicate elements")
    