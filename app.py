from student_manager.manager import add_student, get_all_students, find_student, delete_student
from student_manager.storage import save_students

def display_menu():
    print("\n---student manager---")
    print("1. add student")
    print("2. view all students")
    print("3. search student")
    print("4. delete student")
    print("5. exit")

def main():
    while True:
        display_menu()
        choice = input("enter your choice: ")

        try:
            if choice == "1":
                student_id = input("enter student id: ")
                name = input("enter student name: ")
                age = int(input("enter student age: "))

                add_student(student_id, name, age)
                print("student added successfully")

            elif choice == "2":
                students = get_all_students()
                if not students:
                    print("no students found")
                else:
                    for student in students:
                        print (student)
                
            elif choice == "3":
                student_id = input("enter student id to search: ")
                student = find_student(student_id)
                if student:
                    print(student)
                else:
                    print("student not found")

            elif choice == "4":
                student_id = input("enter student id to delete: ")

                delete_student(student_id)
                print("student deleted successfully")
            elif choice == "5":
                print("exiting student manager")
                break
            else:
                print("invalid choice")

        except Exception as error:
            print("error:", error)

if __name__ == "__main__":
    main()