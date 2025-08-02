import sqlite3

conn = sqlite3.connect('university.db') # copied to 'database.py'
cursor = conn.cursor()

def add_student():
    name = input("Student's name: ")
    age = input("Student's age: ")
    major = input("Sudent's major: ")

    cursor.execute("INSERT INTO students (name, age, major) VALUES (?, ?, ?)", (name, age, major))
    conn.commit()
    print('Alles gut')

def add_course():
    course_name = input("Course name: ")
    instructor = input("Instructors: ")

    cursor.execute("INSERT INTO courses (course_name, instructor) VALUES (?, ?)", (course_name, instructor))
    conn.commit()
    print('Alles gut')

def register_to_course():
    student_id = int(input("Input your ID here: "))
    course_id = int(input("Input your course ID here: "))

    cursor.execute("INSERT INTO student_course (student_id, course_id) VALUES (?, ?)", (student_id, course_id))
    conn.commit()
    print('Alles gut')

def list_students():
    cursor.execute('SELECT * FROM students')
    for row in cursor.fetchall():
        print(row)

def list_courses():
    cursor.execute("SELECT * FROM courses")
    for row in cursor.fetchall():
        print(row)

def students_in_course():
    course_id = int(input("Input your course ID here: "))

    cursor.execute("""SELECT students.id, students.name FROM students
                   JOIN student_course ON students.id = student_course.student_id
                   WHERE student_course.course_id = ?
                   """, (course_id,))
    
    students = cursor.fetchall()
    print(f'Students have been registered to the {course_id} course')
    for student in students:
        print(f'{student[0]} - {student[1]}')

def main_menu():
    while True:
        print("\nMenu")
        print('1. Add Student')
        print('2. Add course')
        print('3. Register student to the Course')
        print('4. Show all students')
        print('5. Show all courses')
        print('6. Show all student of specific course')
        print('0. Exit')
    
        choice = input('Choose Option (0-6): ')
        if choice == "1":
            add_student()

        elif choice == "2":
            add_course()
            
        elif choice == "3":
            register_to_course()
            
        elif choice == "4":
            list_students()
            
        elif choice == "5":
            list_courses()
            
        elif choice == "6":
            students_in_course()
            
        elif choice == "0":
            print('Leaving the programm...')
            break

        else:
            print('Wrong way!')

    conn.close()


if __name__ == "__main__":
    main_menu()