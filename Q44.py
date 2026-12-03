
list1 = [10, 20, 30, 40]

# Using copy() method
list2 = list1.copy()

# Using direct assignment
list3 = list1

list1.append(50)

print("Original list:", list1)
print("Using copy():", list2)
print("Using direct assignment:", list3)
