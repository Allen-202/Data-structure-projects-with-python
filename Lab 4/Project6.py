class AttendanceSystem:
    def __init__(self):
        self.attendance = {}

    # Record attendance for a student on a given date (True = Present, False = Absent)
    def record_attendance(self, reg_no, date, present):
        if reg_no not in self.attendance:
            self.attendance[reg_no] = {}
        self.attendance[reg_no][date] = present

    # 1. How many times has a student attended?
    def times_attended(self, reg_no):
        if reg_no not in self.attendance:
            return 0
        count = 0
        for status in self.attendance[reg_no].values():
            if status:
                count += 1
        return count

    # 2. What percentage of classes has a student attended?
    def attendance_percentage(self, reg_no):
        if reg_no not in self.attendance or len(self.attendance[reg_no]) == 0:
            return 0.0
        records = self.attendance[reg_no]
        total = len(records)
        present = sum(records.values())
        return (present / total) * 100

    # 3. Which students have attendance below 75%?
    def below_threshold(self, threshold=75.0):
        low_attendance = []
        for reg_no in self.attendance:
            if self.attendance_percentage(reg_no) < threshold:
                low_attendance.append(reg_no)
        return low_attendance

    # 4. Who attended a particular lecture?
    def who_attended(self, date):
        present_students = []
        for reg_no, records in self.attendance.items():
            if date in records and records[date]:
                present_students.append(reg_no)
        return present_students

    # 5. Who missed a particular lecture?
    def who_missed(self, date):
        absent_students = []
        for reg_no, records in self.attendance.items():
            if date in records and not records[date]:
                absent_students.append(reg_no)
        return absent_students


att = AttendanceSystem()
att.record_attendance("CS001", "2026-10-01", True)
att.record_attendance("CS001", "2026-10-03", False)
att.record_attendance("CS001", "2026-10-05", True)
att.record_attendance("CS001", "2026-10-07", True)

att.record_attendance("CS002", "2026-10-01", True)
att.record_attendance("CS002", "2026-10-03", False)
att.record_attendance("CS002", "2026-10-05", False)
att.record_attendance("CS002", "2026-10-07", True)

print("CS001 attended:", att.times_attended("CS001"))
print("CS001 percentage:", att.attendance_percentage("CS001"))
print("Below 75%:", att.below_threshold(75))
print("Attended on 2026-10-05:", att.who_attended("2026-10-05"))
print("Missed on 2026-10-05:", att.who_missed("2026-10-05"))