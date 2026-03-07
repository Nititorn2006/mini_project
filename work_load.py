from database import load_data
from collections import defaultdict

def calculate_workload(data):
    load = defaultdict(int)  # Initialize a default dictionary to store the workload for each lecturer
    for course in data.values():
        for lecturer in course["Lecturer"]:
            load[lecturer] += int(course["Credit"][0])

    return load

if __name__ == "__main__":
    data = load_data()
    workload = calculate_workload(data)
    for lecturer, load in workload.items():
        print(f"Lecturer: {lecturer} | Total Load: {load} credits")
