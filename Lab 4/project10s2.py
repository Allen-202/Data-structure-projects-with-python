'''
    Students develop a small student information system containing: 

    The system should support: 

    Suggested Overall Data Structure 
    students = { 
        "CS001": { 
            "name": "John", 
            "programme": "Computer Science", 
            "year": 3, 
    
            "courses": { 
                "DSA", 
                "Database", 
                "Networking" 
            }, 
    
            "marks": { 
                "DSA": 75, 
                "Database": 68, 
                "Networking": 82 
            } 
        } 
    } 
'''

class Student:
    '''
        Student 
        Registration number 
        Name 
        Programme 
        Year 
        Courses 
        Marks 
    '''
    def __init__(self, reg_no, name, programme, year):
        self.reg_no = reg_no
        self.name = name
        self.programme = programme
        self.year = year
        self.courses = set()
        self.marks = {}

    def to_dict(self):
        return {
            'name': self.name,
            'programme': self.programme,
            'year': self.year,
            'courses': set(self.courses),
            'marks': self.marks
        }
        

    @classmethod
    def get_inputs(cls):
        reg_no = input("Enter registration Number: ").upper()
        name = input("Enter Name: ").title()
        programme = input("Enter Your Programme: ").title()
        year = input("Enter Year of Study: ")
        return cls(reg_no, name, programme, year)


        
class StudentManagement:
    ''' ------------------------------------------------
    STUDENT MANAGEMENT
         Add student 
         Delete student 
         Search student 
         Update student 
         Display students 
        -------------------------------------------------
'''

    def __init__(self):
        self.students = {}
        self.offered_courses = set()

    def add_student(self):
        added_student = Student.get_inputs()
        if added_student.reg_no in self.students:
            print(f"{added_student.reg_no} already exists")
            return
        
        self.students[added_student.reg_no] = added_student.to_dict()
        print(f"Student: {added_student.name} successfully added.")

    def delete_student(self, reg_no):
        if not self.students:
            print("No students added yet.")
            return
        
        if reg_no not in self.students:
            print(f"Student with registration number {reg_no} does not exist")
            return
        del self.students[reg_no]
        print(f"student with registration number {reg_no} successfully deleted")
        return

    def search_student(self, reg_no):
        if not self.students:
            print("No students added yet.")
            return
        if reg_no not in self.students:
            print(f"{reg_no} does not exist.")
            return
        display_format(reg_no, self.students[reg_no])
            
    def update_student(self, reg_no):
        if not self.students:
            print("No Students added yet.")
            return
        
        if reg_no not in self.students:
            print(f"{reg_no} does not exist")
            return
        
        print(f"Current Details for {reg_no}")
        display_format(reg_no, self.students[reg_no])
        print("" \
        "\nWhat do you want to update?\n" \
        "A. Name\n" \
        "B. Programme\n" \
        "C. Year\n" \
        "D. Cancel")

        choice = input("Select an option: ").upper()

        if choice == "A":
            new_name = input("Enter new name: ").title()
            self.students[reg_no]['name'] = new_name
            print("Name updated successfully.")
            return

        elif choice == "B":
            new_programme = input("Enter new programme: ").title()
            self.students[reg_no]['programme'] = new_programme
            print("Programme updated successfully.")
            return

        if choice == "C":
            new_year = input("Enter new year: ")
            self.students[reg_no]['year'] = new_year
            print("Year updated successfully.")
            return

        elif choice == "D":
            print("Update Cancelled")
            return
        else:
            print("Invalid Choice")

    def display_student(self):
        if not self.students:
            print("No students added yet.")
            return
        
        for student, details in self.students.items():
            display_format(student, details)


    '''-----------------------------------------------
    COURSE MANAGEMENT
         Add course 
         Register student 
         Drop course 
         Display courses 
        ----------------------------------------------
    '''
    def add_course(self):
        unique_course = input("Enter a course to add: ").capitalize()
        if unique_course in self.offered_courses:
            print("Course already Exists.")
            return
        else:
            self.offered_courses.add(unique_course)
            print(f"{unique_course} successfully added")
            return

    def register_student(self):
        reg_no = input("Enter Student Registration Number: ").upper()
        if not self.students:
            print("No Students Added Yet.")
            return
        if reg_no not in self.students:
            print(f"{reg_no} does not exist.")
            return

        registering_course = input("Enter the course to register: ").title()
        if not self.offered_courses:
            print("No courses offered yet.")
            return

        if registering_course not in self.offered_courses:
            print(f"{registering_course}: not offered.")
            return

        if registering_course in self.students[reg_no]["courses"]:
            print("Student is already registered")
            return
        else:
            self.students[reg_no]["courses"].add(registering_course)
            print(f"Successfully registered for {registering_course}.")
    
    def drop_course(self):
        reg_no = input("Enter Student Registration Number: ").upper()
        if not self.students:
            print("No Students Added Yet.")
            return
        if reg_no not in self.students:
            print(f"{reg_no} does not exist.")
            return

        dropping_course = input("Enter course to drop: ").title()
        if not self.offered_courses:
            print("No courses offered yet.")
            return
        
        if dropping_course not in self.offered_courses:
            print(f"{dropping_course}: not offered.")
            return

        if dropping_course not in self.students[reg_no]["courses"]:
            print(f"Student not registered for {dropping_course}")
            return
        else:
            self.students[reg_no]["courses"].remove(dropping_course)
            if dropping_course in self.students[reg_no]["marks"]:
                del self.students[reg_no]["marks"][dropping_course]
            print(f"Successfully dropped {dropping_course}.")

    def display_courses(self):
        if not self.offered_courses:
            print("No courses currently offered.")
            return
        
        print("-"*20, "Offered courses", "-"*20)
        for course in self.offered_courses:
            print(course)


    '''-------------------------------------------------
    ACADEMIC MANAGEMENT
         Enter marks
         Calculate average
         Determine grade
         Find highest-performing student
         Find lowest-performing student
        ------------------------------------------------
'''
    def enter_marks(self):
        reg_no = input("Enter Student Registration Number: ").upper()
        if not self.students:
            print("No Students Added Yet.")
            return
        if reg_no not in self.students:
            print(f"{reg_no} does not exist.")
            return

        course = input("Enter course: ").title()
        if course not in self.students[reg_no]["courses"]:
            print(f"Student not registered for {course}")
            return

        try:
            mark = float(input("Enter the mark: "))
            if 0 <= mark <=100:
                self.students[reg_no]["marks"][course] = mark
                print("Marks recorded.")
            else:
                print("Invalid mark, must be between 0 - 100.")
        except ValueError:
            ("Invalid input, must be between 0 - 100")
            
    def calculate_average(self, reg_no):
        if not self.students:
            print("No Students Added Yet.")
            return
        if reg_no not in self.students:
            print(f"{reg_no} does not exist.")
            return

        all_marks = self.students[reg_no]["marks"]
        if not all_marks:
            return 0
        else:
            return sum(all_marks.values()) / len(all_marks)

    def determine_grade(self, reg_no):
        average = self.calculate_average(reg_no)
        if average >= 70: return "A"
        elif average >=60: return "B"
        elif average >=50: return "C"
        elif average >=40: return "D"
        else: return "F"

    def highest_student(self):
        if not self.students:
            print("No Students added yet.")
            return

        highest_average = -1
        highest_students = None
        for reg_no, details in self.students.items():
            average = self.calculate_average(reg_no)
            if not details["marks"]:
                continue

            if average > highest_average:
                highest_average = average
                highest_students = details

        print("-"*10, "Highest student", "-"*10)
        display_format(reg_no, highest_students)
        print(f"Average: {highest_average}")

    def lowest_student(self):
        if not self.students:
            print("No Students added yet.")
            return
        
        lowest_average = 101
        lowest_students = None
        for reg_no, details in self.students.items():
            average = self.calculate_average(reg_no)
            if not details["marks"]:
                continue

            if average < lowest_average:
                lowest_average = average
                lowest_students = details

        print("-"*10, "Lowest student", "-"*10)
        display_format(reg_no, lowest_students)
        print(f"Average: {lowest_average}")


    '''---------------------------------------------
    STATISTICAL ANALYSIS
         Number of students 
         Number of students per course 
         Average mark 
         Highest mark 
         Lowest mark 
         Number of unique courses
        -------------------------------------------- 
'''
    def number_of_students(self):
        if len(self.students) == 0:
            print("No students added yet.")
        else:
            print("Total Students:", len(self.students))
    
    def students_per_course(self):
        count = 0
        course = input("Enter Course: ").title()
        if course not in self.offered_courses:
            print(f"{course} not offered.")
            return
        
        for student, courses in self.students.items():
            if course in self.students[student][courses]:
                count +=1
        print(f"Students in {course}: {count}")

    def highest_mark(self):
        self.highest_student()

    def lowest_mark(self):
        self.lowest_student()

    def number_of_courses(self):
        print("Number of Courses:",len(self.offered_courses))

def display_format(student, details):
    print("-"*60)
    print(f"Registration: {student}")
    print(f"Name: {details['name']}")
    print(f"Programme: {details['programme']}")
    print(f"Year: {details['year']}")
    print(f"Courses: {details['courses']}")
    print(f"Marks: {details['marks']}")


system = StudentManagement()
def main():

    running = True
    while running:
        print()
        print("="*20, "STUDENTS SYSTEM", "="*20)

        print("" \
        "1. Manage Students.\n" \
        "2. Manage Courses.\n" \
        "3. Academic Management.\n" \
        "4. Statistical Analysis.\n" \
        "5. Exit.")

        action  = input("Select an Action: ")

        match action:
            case "1":
                while action:
                    print("*"*20, "Student Managenent", "*"*20)
                    print("" \
                    "1. Add Student.\n" \
                    "2. Delete Student.\n" \
                    "3. Search Student.\n" \
                    "4. Update Student.\n" \
                    "5. Display All Students.\n" \
                    "6. Back.")

                    option = input("Select an option: ")
                    print()
                    match option:
                        case "1":
                            system.add_student()
                        case "2":
                            reg_no = input("Enter reg no: ").upper()
                            system.delete_student(reg_no)
                            
                        case "3":
                            reg_no = input("Enter reg no: ").upper()
                            system.search_student(reg_no)
                            
                        case "4":
                            reg_no = input("Enter reg no: ").upper()
                            system.update_student(reg_no)

                        case "5":
                            system.display_student()
                        case "6":
                            break
                        case _:
                            print('Enter valid option')
                
            case "2":
                while action:
                    print("*"*20, "Course Managenent", "*"*20)
                    print("" \
                    "1. Add Course\n" \
                    "2. Register Student.\n" \
                    "3. Drop Course.\n" \
                    "4. Display Courses.\n" \
                    "5. Back.")
        
                    option = input("Select an option: ")
                    print()
                    match option:
                        case "1":
                            system.add_course()
                        case "2":
                            system.register_student()
                        case "3":
                            system.drop_course()
                        case "4":
                            system.display_courses()
                        case "5":
                            break
                        case _:
                            print('Enter valid option')
                
            case "3":
                while action:
                    print("*"*20, "Academic Managenent", "*"*20)
                    print("" \
                    "1. Enter Marks.\n" \
                    "2. Calculate Average.\n" \
                    "3. View grade.\n" \
                    "4. Find Highest Performing Student.\n" \
                    "5. Find Lowest Performing Student.\n"
                    "6. Back.")
        
                    option = input("Select an option: ")
                    print()

                    match option:
                        case "1":
                            system.enter_marks()
                        case "2":
                            reg_no = input("Enter Student Registration Number: ").upper()
                            print(system.calculate_average(reg_no))
                        case "3":
                            reg_no = input("Enter Student Registration Number: ").upper()
                            print(system.determine_grade(reg_no))
                        case "4":
                            system.highest_student()
                        case "5":
                            system.lowest_student()
                        case "6":
                            break
                        case _:
                            print("Enter valid option")


            case "4":
                while action:
                    print("*"*20, "Student Managenent", "*"*20)
                    print("" \
                    "1. Count all Students.\n" \
                    "2. Count Students per course.\n" \
                    "3. View Highest Mark.\n" \
                    "4. View Lowest Mark.\n" \
                    "5. Count All Courses\n" \
                    "6. Back.")
        
                    option = input("Select an option: ")
                    print()
                    match option:
                        case "1":
                            system.number_of_students()
                        case "2":
                            system.students_per_course()
                        case "3":
                            system.highest_mark()
                        case "4":
                            system.lowest_mark()
                        case "5":
                            system.number_of_courses()
                        case "6":
                            break
                        case _:
                            print('Enter valid option')

            case "5":
                running = False
            case _:
                print("Enter Valid Option.")

if __name__ == "__main__":
    main()