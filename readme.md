# Project overview

# Project name: Student Manager
The Student Manager Application is a simple Python based project
that allows users to manage student records such as adding, viewing,
searching, and deleting students. This project is clean code structure, modular design,
documentation, and error handling.

# project features
- add a new students
- view all students
- search student by id
- delete student by id
- store data in JSON file
- error handling for missing data
- simple CLI menu system

# folder structure modulars
different python files for different reposibilities
# data/student.json 
Folder is used to store application data permanently
Students.json this file stores all student records and data is saved in json format
# students_manager/student.py - student class
student class difines student data structure represents a student with basic details like id, name, age, and craeted to_dict() it helps converts student object to a dictionary
# manager.py - Business logic
functions - add_student(),  get_all_students(), find_student(student_id), delete_student(student_id)
# storage.py - file handling
handle file operations such as reads and write data to the json file
# app.py - user interaction 
menu is diplayed
add student - user enters data and this data is saved to json file
view all student - displays all studnets from file
search studnet - search student using student id displays studnet if studnet found
delete student - removes student by id
exit - program exits

# Error handling
the project handling comman errors
empty json - return empty list 
wrong student id - dispalys error message
program crash - prevented using try, except

# commit history - git commit -m " "
- add student class model
- implement json storage
- add studnet manager logic
- craete main(), and menu choice
- add documantation

# how to run the project
1. Clone the repository - git clone repository-url
2. navigate to the project folder - cd project name
3. run the application - python app.py

# conclusion
this student manager fulfills demonstrating
clear folder structure
modular code
meaningful commit history
error handling


