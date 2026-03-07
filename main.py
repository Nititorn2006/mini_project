from database import load_data
from search import search_data
from work_load import calculate_workload   

while True:
    data = load_data()
    command = input(">> ")
    if command.startswith("find_course:"):
        search_data(data[0], command.split("find_course:")[1].strip())
    elif command == "report_load:":
        calculate_workload(data[1])
    elif command == "exit":
        print("Exiting the program.")
        break
    else:
        print("Invalid command.")
