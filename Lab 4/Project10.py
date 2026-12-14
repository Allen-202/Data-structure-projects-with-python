class StudentInfoSystem:
    def __init__(self):
        self.students = {}
        self.courses = set()

    # Student Management 
    def add_student(self, reg_no, name, programme, year):
        if reg_no in self.students:
            return False
        self.students[reg_no] = {
            "name": name,
            "programme": programme,
            "year": year,
            "courses": set(),
            "marks": {}
        }
        return True

    def delete_student(self, reg_no):
        if reg_no in self.students:
            del self.students[reg_no]
            return True
        return False

    def search_student(self, reg_no):
        if reg_no in self.students:
            return self.students[reg_no]
        return None

    def update_student(self, reg_no, name=None, programme=None, year=None):
        if reg_no not in self.students:
            return False
        student = self.students[reg_no]
        if name is not None:
            student["name"] = name
        if programme is not None:
            student["programme"] = programme
        if year is not None:
            student["year"] = year
        return True

    def display_students(self):
        if not self.students:
            print("No students found.")
            return
        for reg_no, info in self.students.items():
            print(f"{reg_no} | {info['name']} | {info['programme']} | Year {info['year']}")
            print(f"  Courses: {info['courses']}")
            print(f"  Marks: {info['marks']}")

    #  Course Management 
    def add_course(self, course_name):
        if course_name not in self.courses:
            self.courses.add(course_name)
            return True
        return False

    def register_student(self, reg_no, course_name):
        if reg_no not in self.students or course_name not in self.courses:
            return False
        self.students[reg_no]["courses"].add(course_name)
        return True

    def drop_course(self, reg_no, course_name):
        if reg_no not in self.students:
            return False
        if course_name not in self.students[reg_no]["courses"]:
            return False
        self.students[reg_no]["courses"].remove(course_name)
        if course_name in self.students[reg_no]["marks"]:
            del self.students[reg_no]["marks"][course_name]
        return True

    def display_courses(self):
        print("Available courses:", self.courses)

    #  Academic Management 
    def enter_marks(self, reg_no, course_name, mark):
        if reg_no not in self.students:
            return False
        if course_name not in self.students[reg_no]["courses"]:
            return False
        self.students[reg_no]["marks"][course_name] = mark
        return True

    def calculate_average(self, reg_no):
        if reg_no not in self.students:
            return None
        marks = self.students[reg_no]["marks"]
        if not marks:
            return 0.0
        return sum(marks.values()) / len(marks)

    def determine_grade(self, reg_no):
        avg = self.calculate_average(reg_no)
        if avg is None:
            return None
        if avg >= 70:
            return "A"
        elif avg >= 60:
            return "B"
        elif avg >= 50:
            return "C"
        elif avg >= 40:
            return "D"
        else:
            return "F"

    def highest_performing_student(self):
        best_reg = None
        best_avg = -1
        for reg_no, info in self.students.items():
            if info["marks"]:
                avg = sum(info["marks"].values()) / len(info["marks"])
                if avg > best_avg:
                    best_avg = avg
                    best_reg = reg_no
        return best_reg, best_avg if best_reg else None

    def lowest_performing_student(self):
        worst_reg = None
        worst_avg = None
        for reg_no, info in self.students.items():
            if info["marks"]:
                avg = sum(info["marks"].values()) / len(info["marks"])
                if worst_avg is None or avg < worst_avg:
                    worst_avg = avg
                    worst_reg = reg_no
        return worst_reg, worst_avg

    #  Statistical Analysis 
    def total_students(self):
        return len(self.students)

    def students_per_course(self):
        counts = {}
        for course in self.courses:
            counts[course] = 0
        for info in self.students.values():
            for course in info["courses"]:
                if course in counts:
                    counts[course] += 1
        return counts

    def overall_average_mark(self):
        all_marks = []
        for info in self.students.values():
            all_marks.extend(info["marks"].values())
        if not all_marks:
            return 0.0
        return sum(all_marks) / len(all_marks)

    def highest_mark(self):
        all_marks = []
        for info in self.students.values():
            all_marks.extend(info["marks"].values())
        return max(all_marks) if all_marks else None

    def lowest_mark(self):
        all_marks = []
        for info in self.students.values():
            all_marks.extend(info["marks"].values())
        return min(all_marks) if all_marks else None

    def unique_courses_count(self):
        unique = set()
        for info in self.students.values():
            unique.update(info["courses"])
        return len(unique)


sys = StudentInfoSystem()
sys.add_student("CS001", "Willie", "Computer Science", 3)
sys.add_student("CS002", "Paul", "Computer Science", 3)

sys.add_course("DSA")
sys.add_course("Database")
sys.add_course("Networking")

sys.register_student("CS001", "DSA")
sys.register_student("CS001", "Database")
sys.register_student("CS001", "Networking")

sys.register_student("CS002", "DSA")
sys.register_student("CS002", "Database")

sys.enter_marks("CS001", "DSA", 75)
sys.enter_marks("CS001", "Database", 68)
sys.enter_marks("CS001", "Networking", 82)

sys.enter_marks("CS002", "DSA", 85)
sys.enter_marks("CS002", "Database", 79)

sys.display_students()
print("CS001 Average & Grade:", sys.calculate_average("CS001"), sys.determine_grade("CS001"))
print("Highest performing:", sys.highest_performing_student())
print("Lowest performing:", sys.lowest_performing_student())
print("Total students:", sys.total_students())
print("Students per course:", sys.students_per_course())
print("Overall average mark:", sys.overall_average_mark())
print("Highest mark:", sys.highest_mark())
print("Lowest mark:", sys.lowest_mark())
print("Unique courses count:", sys.unique_courses_count())