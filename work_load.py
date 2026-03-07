from database import load_data
import time

def calculate_workload(data):
    for lecturer, load in data.items():
        print(f"Lecturer: {lecturer} | Total Load: {load} credits")
    
if __name__ == "__main__":
    data = load_data()
    start = time.time()
    for _ in range(1000):
        calculate_workload(data[1])
    end = time.time()
    print(f"Workload calculation completed in {end - start:.6f} seconds.")

