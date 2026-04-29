
def triage_priority(patient):
    if patient.severity >= 4:
        return "CRITICAL"
    elif patient.severity == 3:
        return "HIGH"
    elif patient.severity == 2:
        return "MEDIUM"
    else:
        return "LOW"

def find_available_hospital(hospitals_dict):
    # hospitals_dict is now a dictionary: {name: Hospital object}
    for hospital in hospitals_dict.values():
        if not hospital.is_full():
            return hospital
    return None