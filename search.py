from database import load_data

def search_data(code, data):
    if code in data:
        return data[code]
    
    return None

if __name__ == "__main__":
    data = load_data()
    course_code = input(">> find_course: ")

    result = search_data(course_code, data)

    if result:
        print(f"Name: {result['Name']}")
        print(f"Credits: {result['Credit']}")
        Lacturer = []
        for lecturer in result['Lecturer']:
            Lacturer.append(lecturer) if lecturer not in Lacturer else None
        print(f"Lecturers: {', '.join(Lacturer)}")
    else:
        print("Course not found.")
