from database import load_data
import time

def search_data(data, course_code):
    if course_code in data:
        result = data[course_code]
    if result:
        print(f"Name: {result['Name']}")
        print(f"Credits: {result['Credit']}")
        Lacturer = []
        for lecturer in result['Lecturer']:
            Lacturer.append(lecturer) if lecturer not in Lacturer else None
        print(f"Lecturers: {', '.join(Lacturer)}")
    else:
        print("Course not found.")

if __name__ == "__main__":
    data = load_data()

    start_time = time.time()
    code = "10123108"
    for _ in range(1000):
        result = search_data(data[0], code)
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print(f"Search completed in {elapsed_time:.6f} seconds.")
