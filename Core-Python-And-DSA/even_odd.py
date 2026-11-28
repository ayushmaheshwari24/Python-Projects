size = int(input("Enter the size of array: "))
arr = []
for i in range(size):
    number = int(input(f"Enter element {i+1}: "))
    arr.append(number)
even_num = 0
odd_num = 0
for num in arr:
    if num % 2 == 0:
        even_num += 1
    else:
        odd_num += 1
print(f"Even numbers in this array: {even_num}")
print(f"Odd numbers in this array: {odd_num}")
