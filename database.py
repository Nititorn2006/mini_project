import csv
import os
from collections import defaultdict

def load_data(): # O(n)
    courses = {}
    lecturer_workload = defaultdict(int)

    file_path = os.path.join(os.path.dirname(__file__), "cpre_subject.csv")

    with open(file_path, encoding="utf-8") as file:
        reader = csv.DictReader(file, delimiter="\t")

        for row in reader:
            code = row["CourseCode"]
            lecturer = row["Lecturer"]
            credit = int(row["Credit"].partition("(")[0])

            if code not in courses:
                courses[code] = {
                    "CourseCode": code,
                    "Name": row["Name"],
                    "Type": row["Type"],
                    "Credit": row["Credit"],
                    "Semester": row["Semester"],
                    "Lecturer": []
                }

            courses[code]["Lecturer"].append(lecturer)

            lecturer_workload[lecturer] += credit

    return courses, lecturer_workload


if __name__ == "__main__":
    data = load_data()
    for code, course in data[0].items():
        print(f"Course Code: {code}")
        print(f"Name: {course['Name']}")
        print(f"Type: {course['Type']}")
        print(f"Credit: {course['Credit']}")
        print(f"Semester: {course['Semester']}")
        print(f"Lecturers: {', '.join(course['Lecturer'])}")
        print()