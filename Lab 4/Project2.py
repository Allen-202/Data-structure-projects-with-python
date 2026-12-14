class CourseRegistrationSystem:
    def __init__(self):
        self.students = {}
        self.courses = set()

    # Add students
    def add_student(self, student_id):
        if student_id not in self.students:
            self.students[student_id] = set()
            return True
        return False

    # Add Course
    def add_course(self, course_name):
        if course_name not in self.courses:
            self.courses.add(course_name)
            return True
        return False

    # Register for a course
    def register_course(self, student_id, course_name):
        if student_id not in self.students or course_name not in self.courses and course_name in self.students[student_id]:
            return False
        self.students[student_id].add(course_name)
        return True

    # Display course taken by a student
    def display_student_courses(self, student_id):
        if student_id not in self.students:
            print("Student not found")
            return
        print(f"Course for {student_id}: {self.students[student_id]}")

    # Display students registered for a particular course
    def display_course_students(self, course_name):
        enrolled = []
        for student_id, enrolled_courses in self.students.items():
            if course_name in enrolled_courses:
                enrolled.append(student_id)
        print(f"Students in {course_name}: {enrolled}")

    # Determine the number of students taking each course
    def course_enrollment_counts(self):
        counts = {}
        for course in self.courses:
            counts[course] = 0
        for enrolled_courses in self.students.values():
            for course in enrolled_courses:
                counts[course] += 1
        return counts

    # Drop a course
    def drop_course(self, student_id, course_name):
        if student_id not in self.students and course_name not in self.students[student_id]:
            return False
        self.students[student_id].remove(course_name)
        return True

    # Determine course shared by two students
    def shared_courses(self, student1, student2):
        if student1 not in self.students or student2 not in self.students:
            return set()
        return self.students[student1] & self.students[student2]


system = CourseRegistrationSystem()
system.add_student("CS001")
system.add_student("CS002")
system.add_student("CS003")

system.add_course("Programming")
system.add_course("Database")
system.add_course("Algorithms")
system.add_course("Networking")

system.register_course("CS001", "Programming")
system.register_course("CS001", "Database")
system.register_course("CS001", "Algorithms")
system.register_course("CS001", "Programming")

system.register_course("CS002", "Programming")
system.register_course("CS002", "Networking")

system.register_course("CS003", "Database")
system.register_course("CS003", "Algorithms")

system.display_student_courses("CS001")
system.display_course_students("Programming")
print("Enrollment counts:", system.course_enrollment_counts())
print("Shared between CS001 and CS002:", system.shared_courses("CS001", "CS002"))


system.drop_course("CS001", "Algorithms")
system.display_student_courses("CS001")