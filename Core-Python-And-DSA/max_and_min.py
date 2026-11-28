size = int(input("Enter the size of array: "))
arr = []

for i in range(size):
    number = int(input(f"Enter element {i+1}: "))
    arr.append(number)

max_num = arr[0]
min_num = arr[0]

for num in arr:
    if num < min_num:
        min_num = num
    elif num > max_num:
        max_num = num

print("Minimum number:", min_num)
print("Maximum number:", max_num)
