class Student:
    """represents a student with basic details"""
    def __init__(self, student_id, name, age, ):
        self.student_id = student_id
        self.name = name
        self.age = age
        
    def to_dict(self):
        """converts the student object to dictionary"""
        return {
            "student_id": self.student_id,
            "name": self.name,
            "age": self.age
        }