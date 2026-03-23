from database import load_data
import time

def search_data(data, course_code): # O(1)
    result = data.get(course_code)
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
    course_code = "10123229"
    for _ in range(1000):
        result = search_data(data[0], course_code)
    end_time = time.time()
    elapsed_time = end_time - start_time
    
    print(f"Search completed in {elapsed_time:.6f} seconds.")
