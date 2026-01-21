from student_manager.student import Student
from student_manager.storage import load_students, save_students

def add_student(student_id, name, age):
    """adds a new student to the storage"""
    students = load_students()
    for student in students:
        if student["student_id"] == student_id:
            raise ValueError("student id already exists")
        
    new_student = Student(student_id, name, age)
    students.append(new_student.to_dict())
    save_students(students)


def get_all_students():
    return load_students()

def find_student(student_id):
    """finds a student by student_id"""
    students = load_students()
    for student in students:
        if student["student_id"] == student_id:
            return student
        return None
    
def delete_student(student_id):
    """deletes a student by student_id"""
    students = load_students()
    updated_students = [student for student in students if student["student_id"] != student_id]
    save_students(updated_students)