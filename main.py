from database import load_data
from search import search_data
from work_load import calculate_workload   


data = load_data()
command = input(">> ")
if command.startswith("find_course:"):
    course_code = command.split(" ")[1]
    result = search_data(course_code, data)
    if result:
        print(f"Name: {result['Name']}")
        print(f"Credits: {result['Credit']}")
        Lacturer = []
        for lecturer in result['Lecturer']:
            Lacturer.append(lecturer) if lecturer not in Lacturer else None
        print(f"Lecturers: {', '.join(Lacturer)}")
elif command == "report_load:":
    workload = calculate_workload(data)
    for lecturer, load in workload.items():
        print(f"Lecturer: {lecturer} | Total Load: {load} credits")
else:
    print("Invalid command.")
