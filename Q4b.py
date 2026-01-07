# b) Write a mongo DB program to create a 'student' collection having
# fields : Roll No, Name, Course, Marks, Grade point. Write a code to
# perform following operations:
#      i) Insert 5 documents into Student collection.
#      ii) Find students having marks between 80 to 90.
#      iii) Update name of a student whose roll no.is 5.
#      iv) Display top 3 students according to their grade points.
#      v) Display students having highest grade points.
#      vi) Find all students having course 'MCA'.
#      vii) Display all student's in the descending order of marks.



# Create database and collection
db = client["SchoolDB"]
students = db["Student"]

# i) Insert 5 documents
students.insert_many([
    {"RollNo": 1, "Name": "Ajay", "Course": "MCA", "Marks": 85, "GradePoint": 9},
    {"RollNo": 2, "Name": "Vijay", "Course": "BCA", "Marks": 78, "GradePoint": 8},
    {"RollNo": 3, "Name": "Ganesh", "Course": "MCA", "Marks": 90, "GradePoint": 10},
    {"RollNo": 4, "Name": "Paresh", "Course": "BSc", "Marks": 82, "GradePoint": 8.5},
    {"RollNo": 5, "Name": "Mahesh", "Course": "MCA", "Marks": 88, "GradePoint": 9.5}
])

# ii) Find students having marks between 80 to 90
print("\nStudents with marks between 80 and 90:")
for s in students.find({"Marks": {"$gte": 80, "$lte": 90}}):
    print(s)

# iii) Update name of student whose roll no. is 5
students.update_one({"RollNo": 5}, {"$set": {"Name": "Mahesh Kumar"}})

# iv) Display top 3 students according to grade points
print("\nTop 3 students by Grade Point:")
for s in students.find().sort("GradePoint", -1).limit(3):
    print(s)

# v) Display students having highest grade points
max_gp = students.find_one(sort=[("GradePoint", -1)])["GradePoint"]
print("\nStudents with highest Grade Point:")
for s in students.find({"GradePoint": max_gp}):
    print(s)

# vi) Find all students having course 'MCA'
print("\nStudents in MCA course:")
for s in students.find({"Course": "MCA"}):
    print(s)

# vii) Display all students in descending order of marks
print("\nAll students in descending order of Marks:")
for s in students.find().sort("Marks", -1):
    print(s)
