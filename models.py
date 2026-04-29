
class Hospital:
    def __init__(self, name, total_beds):
        self.name = name
        self.total_beds = total_beds
        self.available_beds = total_beds
        self.patients = {}  # Dictionary: {patient_name: patient_object}

    def allocate_bed(self, patient):
        if self.available_beds > 0:
            self.available_beds -= 1
            self.patients[patient.name] = patient  # Store in dictionary
            return True
        return False

    #DISCHARGE — frees up a bed
    def discharge(self, patient_name):
        if patient_name in self.patients:
            del self.patients[patient_name]      # Remove from dictionary
            self.available_beds += 1             # Free up the bed
            print(f" {patient_name} has been discharged. Beds available: {self.available_beds}")
            return True
        else:
            print(f"⚠️ Patient '{patient_name}' not found in {self.name}.")
            return False

    def is_full(self):
        return self.available_beds == 0

    def __repr__(self):
        return f"{self.name} | Beds: {self.available_beds}/{self.total_beds}"


class Patient:
    def __init__(self, name, age, severity):
        self.name = name
        self.age = age
        self.severity = severity