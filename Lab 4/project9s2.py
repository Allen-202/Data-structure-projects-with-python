'''
Develop a system that stores patient information. Each patient has: 
 Patient ID 
 Name 
 Age 
 Department 
 Diagnosis 
 Priority 
The system should: 
1. Register a patient. 
2. Search for a patient. 
3. Update patient information. 
4. Remove a patient. 
5. Display patients. 
6. Identify patients according to priority. 
7. Display patients waiting for treatment. 
'''

class Patient:
    def __init__(self, patient_id, name, age, department, diagnosis, priority):
        self.patient_id = patient_id
        self.name = name
        self.age = age
        self.department = department
        self.diagnosis = diagnosis
        self.priority = priority

    def to_dict(self):
        return{
            'name': self.name,
            'age': self.age,
            'department': self.department,
            'diagnosis': self.diagnosis,
            'priority': self.priority
        }

class PatientManagement:
    def __init__(self):
        self.patients = {}
        self.priority_list = {'Treated', 'Severe', 'Mild', 'High'}

    def register_patient(self):
        patient_id = input("Enter patient ID: ").upper()
        if patient_id in self.patients:
            print("Patient Already registered.")
            return
        if not patient_id:
            print("Patient ID cannot be empty.")
            return

        name = input("Enter patient name: ").title()
        if not name:
            print("Patient name cannot be empty.")
            return

        try:
            age_test = int(input("Enter patient age: "))
        except ValueError:
            print("Invalid input, age can only be a number")
            return

        age = age_test
        department = input("Enter a department: ").title()
        diagnosis = input("Enter a diagnosis: ").title()
        priority = input("Select a priority from the given [Treated, Severe, Mild, High]: ").title()
        if priority not in self.priority_list:
            print("Select an appropriate priority.")
            return

        new_patient = Patient(patient_id, name, age, department, diagnosis, priority)
        self.patients[new_patient.patient_id] = new_patient.to_dict()

        print(f"Patient: {name} successfully registered")

    def search_patient(self):
        patient_id = input("Enter patient ID: ")
        if not self.patients:
            print("No Patients Added yet.")
            return
        if patient_id not in self.patients():
            print("Patient not found.")
            return

        for patient, details in self.patients.items():
            if patient == patient_id:
                print("-"*40)
                display_format(patient_id, details)


    def delete_patient(self, patient_id):
        if not self.patients:
            print("No Patients Added yet.")
            return
        if patient_id not in self.patients():
            print("Patient not found.")
            return

        del self.patients[patient_id]
        print(f"Patient {patient_id} deleted successfully.")
        return

    def update_patient(self, patient_id):
        if not self.patients:
            print("No Patients Added yet.")
            return
        if patient_id not in self.patients:
            print("Patient not found.")
            return

        print(f"Current details for {patient_id}")
        display_format(patient_id, self.patients[patient_id])

        print("" \
        "What do you want to update?\n" \
        "A. name.\n" \
        "B. Age.\n" \
        "C. department.\n" \
        "D. Diagnosis.\n" \
        "E. Priority\n" \
        "F. Cancel")

        choice = input("Select an Option: ").upper()
        if choice == "A":
            new_name = input("Enter new name: ").title()
            self.patients[patient_id]['name'] = new_name
            print("Name updated successfully")
            return
        elif choice == "B":
            new_age = int(input("Enter new age: "))
            self.patients[patient_id]['age'] = new_age
            print("Age updated successfully")
            return
        elif choice == "C":
            new_department = input("Enter new department: ").title()
            self.patients[patient_id]['department'] = new_department
            print("Department updated successfully")
            return
        elif choice == "D":
            new_diagnosis = input("Enter new diagnosis: ").title()
            self.patients[patient_id]['diagnosis'] = new_diagnosis
            print("Diagnosis updated successfully")
            return
        elif choice == "E":
            new_priority = input("Enter new priority: ").title()
            self.patients[patient_id]['priority'] = new_priority
            print("Priority updated successfully")
            return
        elif choice == "F":
            print("Update Cancelled")
            return
        else:
            print("Invalid Choice")

    def display_patients(self):
        print("*"*20, "All Patients", "*"*20)
        for patient, details in self.patients.items():
            display_format(patient, details)

    def priority_display(self):
        priority = input("Enter a priority to view patients [Treated, Severe, Mild, High]: ").title()
        if not self.patients:
            print("No patients Added yet.")
            return

        for patient, details in self.patients.items():
            if details['priority'] == priority:
                display_format(patient, details)

    def untreated_patients(self):
        if not self.patients:
            print("No patients Added yet.")
            return

        print("-"*20, "Untreated patients", "-"*20)

        for patient, details in self.patients.items():
            if details['priority'] != 'Treated':
                display_format(patient, details)

        
def display_format(patient, details):
    print(f"Patient Id: {patient:^50}")
    print(f"Name: {details['name']:^50}")
    print(f"Age: {details['age']:^50}")
    print(f"Department: {details['department']:^50}")
    print(f"Diagnosis: {details['diagnosis']:^50}")
    print(f"Priority: {details['priority']:^50}")
    print("-"*50)


def main():
    system = PatientManagement()

    running = True
    while running:
        print("="*20, "PATIENT MANAGEMENT SYSTEM", "="*20)
        print(""
        "1. Register Patient.\n"
        "2. Search for a patient.\n"
        "3. Update a patient\n"
        "4. Delete a patient.\n"
        "5. Display patients.\n"
        "6. Identify patient according to priority.\n"
        "7. Display patients waiting for treatment.\n"
        "8. Exit")

        option = input("Select an option: ")
        print()

        match option:
            case "1":
                system.register_patient()
            case "2":
                system.search_patient()
            case "3":
                patient_id = input("Enter patient ID to delete: ").upper()
                system.update_patient(patient_id)
            case "4":
                patient_id = input("Enter patient ID to delete: ").upper()
                system.delete_patient(patient_id)
            case "5":
                system.display_patients()
            case "6":
                system.priority_display()
            case "7":
                system.untreated_patients()
            case "8":
                running = False
            case _:
                print("Enter valid option")

        print()

if __name__ == "__main__":
    main()