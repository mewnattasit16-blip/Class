class Student:
    def __init__(self, name, student_id, age, grade):
        """
        Initialize a Student object with basic information
        
        Args:
            name (str): Student's name
            student_id (str): Student's ID number
            age (int): Student's age
            grade (str): Student's grade level
        """
        self.name = name
        self.student_id = student_id
        self.age = age
        self.grade = grade
        self.subjects = []  # List to store subjects
        self.gpa = 0.0  # Grade Point Average
    
    def get_name(self):
        """Get the student's name"""
        return self.name
    
    def get_student_id(self):
        """Get the student's ID"""
        return self.student_id
    
    def get_age(self):
        """Get the student's age"""
        return self.age
    
    def get_grade(self):
        """Get the student's grade level"""
        return self.grade
    
    def get_gpa(self):
        """Get the student's GPA"""
        return self.gpa
    
    def set_name(self, name):
        """Set the student's name"""
        self.name = name
    
    def set_student_id(self, student_id):
        """Set the student's ID"""
        self.student_id = student_id
    
    def set_age(self, age):
        """Set the student's age"""
        self.age = age
    
    def set_grade(self, grade):
        """Set the student's grade level"""
        self.grade = grade
    
    def add_subject(self, subject):
        """Add a subject to the student's list"""
        self.subjects.append(subject)
    
    def remove_subject(self, subject):
        """Remove a subject from the student's list"""
        if subject in self.subjects:
            self.subjects.remove(subject)
    
    def get_subjects(self):
        """Get the list of subjects"""
        return self.subjects
    
    def set_gpa(self, gpa):
        """Set the student's GPA"""
        if 0.0 <= gpa <= 4.0:
            self.gpa = gpa
        else:
            print("GPA must be between 0.0 and 4.0")
    
    def calculate_grade_level(self):
        """Calculate grade level based on age"""
        if self.age >= 18:
            return "University"
        elif self.age >= 15:
            return "High School"
        elif self.age >= 12:
            return "Middle School"
        else:
            return "Elementary School"
    
    def __str__(self):
        """String representation of the Student object"""
        return f"Student: {self.name} (ID: {self.student_id}), Age: {self.age}, Grade: {self.grade}, GPA: {self.gpa}"
    
    def __repr__(self):
        """Detailed string representation of the Student object"""
        return f"Student(name='{self.name}', student_id='{self.student_id}', age={self.age}, grade='{self.grade}', gpa={self.gpa})"


# Example usage
if __name__ == "__main__":
    # Create student objects
    student1 = Student("John Doe", "S001", 16, "10th Grade")
    student2 = Student("Jane Smith", "S002", 17, "11th Grade")
    
    # Display information about both students
    print("=== Student Information ===")
    print(f"Student 1: {student1}")
    print(f"Student 2: {student2}")
    
    # Add subjects
    student1.add_subject("Mathematics")
    student1.add_subject("Science")
    student1.add_subject("English")
    
    student2.add_subject("History")
    student2.add_subject("Art")
    student2.add_subject("Physics")
    
    # Set GPA
    student1.set_gpa(3.5)
    student2.set_gpa(3.8)
    
    print("\n=== Detailed Information ===")
    print(f"{student1.get_name()}'s subjects: {student1.get_subjects()}")
    print(f"{student2.get_name()}'s subjects: {student2.get_subjects()}")
    
    print(f"\n{student1.get_name()}'s education level: {student1.calculate_grade_level()}")
    print(f"{student2.get_name()}'s education level: {student2.calculate_grade_level()}")
    
    # Modify information
    print("\n=== After Modification ===")
    student1.set_age(17)
    student1.set_grade("11th Grade")
    student1.set_gpa(3.7)
    
    print(f"Updated Student 1: {student1}")
    print(f"Updated education level: {student1.calculate_grade_level()}")
    
    # Simple example of creating student1 object
    print("\n=== Simple Example ===")
    student1 = Student("Alice Johnson", "S123", 15, "9th Grade")
    print(f"Created student1: {student1}")
    
    # Add some subjects and set GPA
    student1.add_subject("Math")
    student1.add_subject("Science")
    student1.add_subject("English")
    student1.set_gpa(3.2)
    
    print(f"Student1 subjects: {student1.get_subjects()}")
    print(f"Student1 GPA: {student1.get_gpa()}")
    print(f"Education level: {student1.calculate_grade_level()}")
