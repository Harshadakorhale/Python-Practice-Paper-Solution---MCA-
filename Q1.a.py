# Create a dictionary with 5 elements
student = {
    1: "Amit",
    2: "Riya",
    3: "Sohan",
    4: "Neha",
    5: "Pooja"
}

# i) Display all the keys
print("All keys in dictionary:")
print(student.keys())

# ii) Add new key-value pair
student[6] = "Rahul"
print("\nAfter adding new element:")
print(student)

# iii) Delete specific element from dictionary
del student[3]
print("\nAfter deleting key 3:")
print(student)

# iv) Modify value of a particular key
student[2] = "Riya Sharma"
print("\nAfter modifying value of key 2:")
print(student)
