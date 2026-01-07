# Define the Student class
class Student:
    def __init__(self, first_name, last_name, qualification):
        self.first_name = first_name
        self.last_name = last_name
        self.qualification = qualification

    def update_qualification(self, new_qualification):
        self.qualification = new_qualification

    def display_details(self):
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Qualification: {self.qualification}")

# Main program
s1 = Student("Amit", "Sharma", "BSc")
s1.display_details()

print("\nUpdating Qualification...")
s1.update_qualification("MSc")
s1.display_details()
