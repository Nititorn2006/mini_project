import csv
import os
from collections import defaultdict

def load_data():
    courses = defaultdict(lambda: {
        "CourseCode": "",
        "Name": "",
        "Type": "",
        "Credit": "",
        "Semester": "",
        "Lecturer": []
    })

    file_path = os.path.join(os.path.dirname(__file__), "cpre_subject.csv")

    with open(file_path) as file:
        reader = csv.DictReader(file, delimiter='\t')

        for row in reader:
            code = row["CourseCode"]
            lecturer = row["Lecturer"]

            course = courses[code]

            course["CourseCode"] = code
            course["Name"] = row["Name"]
            course["Type"] = row["Type"]
            course["Credit"] = row["Credit"]
            course["Semester"] = row["Semester"]
            course["Lecturer"].append(lecturer)


    return dict(courses)


if __name__ == "__main__":
    data = load_data()
    for code, course in data.items():
        print(f"Course Code: {code}")
        print(f"Name: {course['Name']}")
        print(f"Type: {course['Type']}")
        print(f"Credit: {course['Credit']}")
        print(f"Semester: {course['Semester']}")
        print(f"Lecturers: {', '.join(course['Lecturer'])}")
        print()