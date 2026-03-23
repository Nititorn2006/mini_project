from database import load_data
import time

def calculate_workload(data): # O(1)*n = O(n)
    for lecturer, load in data.items(): # O(n)
        print(f"Lecturer: {lecturer} | Total Load: {load} credits") # O(1)
    
if __name__ == "__main__": # O(1)
    data = load_data() # O(1)
    start = time.time() # O(1)
    for _ in range(1000): # O(n) ; n = 1000 (จำนวนรอบที่รัน)
        calculate_workload(data[1]) # O(1)
    end = time.time() # O(1)
    print(f"Workload calculation completed in {end - start:.6f} seconds.") # O(1)