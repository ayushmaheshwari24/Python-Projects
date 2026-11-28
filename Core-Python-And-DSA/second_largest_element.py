size  = int(input("Enter the size of array:-"))
arr = [ ]
for i in range(size):
    element = input(f"Enter element{i+1}:")
    arr.append(element)
if size < 2:
    print("Array should have at least two elements.")
else:
    if arr[0] > arr[1]:
        largest = arr[0]
        second_largest = arr[1]
    else:
        largest = arr[1]
        second_largest = arr[0]
    for i in range(2, size):
        if arr[i] > largest:
            second_largest = largest
            largest = arr[i]
        elif arr[i] > second_largest and arr[i] != largest:
          second_largest = arr[i]

    print("The second largest element is:", second_largest)
