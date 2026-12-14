class HospitalSystem:
    def __init__(self):
        self.patients = {}

    # 1. Register a patient
    def register_patient(self, patient_id, name, age, department, diagnosis, priority):
        if patient_id in self.patients:
            return False
        self.patients[patient_id] = {
            "name": name,
            "age": age,
            "department": department,
            "diagnosis": diagnosis,
            "priority": priority,
            "treated": False
        }
        return True

    # 2. Search for a patient
    def search_patient(self, patient_id):
        if patient_id in self.patients:
            return self.patients[patient_id]
        return None

    # 3. Update patient information
    def update_patient(self, patient_id, name=None, age=None, department=None, diagnosis=None, priority=None, treated=None):
        if patient_id not in self.patients:
            return False
        record = self.patients[patient_id]
        if name is not None:
            record["name"] = name
        if age is not None:
            record["age"] = age
        if department is not None:
            record["department"] = department
        if diagnosis is not None:
            record["diagnosis"] = diagnosis
        if priority is not None:
            record["priority"] = priority
        if treated is not None:
            record["treated"] = treated
        return True

    # 4. Remove a patient
    def remove_patient(self, patient_id):
        if patient_id in self.patients:
            del self.patients[patient_id]
            return True
        return False

    # 5. Display patients
    def display_patients(self):
        if not self.patients:
            print("No patients registered.")
            return
        for patient_id, info in self.patients.items():
            status = "Treated" if info["treated"] else "Waiting"
            print(f"{patient_id} - {info['name']} | Age: {info['age']} | Dept: {info['department']} | Diagnosis: {info['diagnosis']} | Priority: {info['priority']} | {status}")

    # 6. Identify patients according to priority (either a specific level or sorted by priority)
    def patients_by_priority(self, priority=None):
        if priority is not None:
            matched = []
            for patient_id, info in self.patients.items():
                if info["priority"] == priority:
                    matched.append((patient_id, info))
            return matched

        # Sort all patients by priority value (assuming lower number = higher priority, e.g., 1 is highest)
        sorted_list = sorted(self.patients.items(), key=lambda item: item[1]["priority"])
        return sorted_list

    # 7. Display patients waiting for treatment
    def display_waiting_patients(self):
        waiting = []
        for patient_id, info in self.patients.items():
            if not info["treated"]:
                waiting.append((patient_id, info))

        if not waiting:
            print("No patients waiting for treatment.")
            return

        print("Patients waiting for treatment:")
        for patient_id, info in waiting:
            print(f"{patient_id} - {info['name']} | Dept: {info['department']} | Priority: {info['priority']} | Diagnosis: {info['diagnosis']}")


hospital = HospitalSystem()
hospital.register_patient("PT001", "Alice Wanjiku", 34, "Outpatient", "Malaria", 2)
hospital.register_patient("PT002", "Brian Otieno", 58, "Emergency", "Chest Pain", 1)
hospital.register_patient("PT003", "Grace Muthoni", 12, "Pediatrics", "Flu", 3)

print("Search PT002:", hospital.search_patient("PT002"))
hospital.update_patient("PT001", diagnosis="Typhoid", priority=1)

print("\nAll Patients:")
hospital.display_patients()

print("\nPriority 1 Patients:")
for pid, data in hospital.patients_by_priority(1):
    print(pid, data["name"], data["diagnosis"])

print("\nWaiting List:")
hospital.display_waiting_patients()

hospital.update_patient("PT002", treated=True)
print("\nAfter treating PT002:")
hospital.display_waiting_patients()

hospital.remove_patient("PT003")
print("\nAfter removing PT003:")
hospital.display_patients()