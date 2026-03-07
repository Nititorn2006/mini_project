import csv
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

    with open(r'C:\Users\polna\Dev\Mini Project\Cpre Subject.csv', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f, delimiter='\t')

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