
numbers = [10, 20, 30, 40, 50]

num = int(input("Enter element: "))

if num in numbers:
    print("Index of element:", numbers.index(num))
else:
    print("Element not found")
