from models import Patient, Hospital
from utils import triage_priority, find_available_hospital

# CHALLENGE: Dictionary instead of list for O(1) lookup
hospitals = {
    "Korle-Bu":                  Hospital("Korle-Bu", 5000),
    "37 Military":               Hospital("37 Military", 3000),
    "Tema General":              Hospital("Tema General", 2000),
    "Cape Coast Teaching":       Hospital("Cape Coast Teaching", 1500),
    "Komfo Anokye Teaching":     Hospital("Komfo Anokye Teaching", 10000),
    "Tamale Teaching":           Hospital("Tamale Teaching", 8000),
    "Ho Teaching":               Hospital("Ho Teaching", 5000),
    "Sunyani Regional":          Hospital("Sunyani Regional", 3000),
    "Effia Nkwanta Regional":    Hospital("Effia Nkwanta Regional", 2000),
    "Koforidua Regional":        Hospital("Koforidua Regional", 1000),
    "Bolgatanga Regional":       Hospital("Bolgatanga Regional", 500)
}

# Track which hospital each patient was admitted to
admitted_patients = {}  # {patient_name: hospital_name}


def run_system():
    print("--- Emergency Bed Referral System ---")

    # LOGIC: while loop — keeps running until user types 'exit'
    while True:
        print("\nOptions: [1] Admit Patient  [2] Discharge Patient  [3] View Hospitals  [exit] Quit")
        choice = input("Choose an option: ").strip().lower()

        if choice == "exit":
            print("Shut down")
            break

        elif choice == "1":
            name = input("Patient Name: ").strip()
            age = int(input("Patients age: "))
            severity = int(input("Enter Severity (1-5): "))

            patient = Patient(name, age, severity)
            priority = triage_priority(patient)
            print(f"Triage Result: {priority} PRIORITY")

            target_hospital = find_available_hospital(hospitals)

            if target_hospital:  
                if target_hospital.allocate_bed(patient):
                    admitted_patients[name] = target_hospital.name  # Track admission
                    print(f" Bed assigned to {name} at {target_hospital.name}.")
            else:
                print(" NO BEDS AVAILABLE in the network! Hospital emergency protocols Initiated.")

        elif choice == "2":
            #  DISCHARGED: free up the bed
            patient_name = input(" Patient Name to Discharge: ").strip()

            if patient_name in admitted_patients:
                hospital_name = admitted_patients[patient_name]
                hospitals[hospital_name].discharge(patient_name)  # O(1) dict lookup
                del admitted_patients[patient_name]
            else:
                print(f"'{patient_name}' is not currently admitted anywhere.")

        elif choice == "3":
            print("\n--- Hospital Status ---")
            for hospital in hospitals.values():
                print(hospital)


if __name__ == "__main__":
    run_system()

