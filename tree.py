import csv
import time

class Tree:
    def __init__(self, size): # O(1)
        self.tree = [None] * size

    def set_root(self, course_code): # O(1)
        self.tree[0] = course_code
    
    def set_left(self, course_code, parent_index): # O(1)
        left_index = 2 * (parent_index + 1)
        self.tree[left_index] = course_code

        return left_index
    
    def set_right(self, course_code, parent_index): # O(1)
        right_index = 2 * (parent_index + 2)
        self.tree[right_index] = course_code

        return right_index
    
    def get_left_index(self, parent_index): # O(1)
        left_index = 2 * (parent_index + 1)
        
        if parent_index >= len(self.tree) or self.tree[left_index] is None:
            return None
        
        return self.tree[left_index]
    
    def get_right_index(self, parent_index): # O(1)
        right_index = 2 * (parent_index + 2)

        if parent_index >= len(self.tree) or self.tree[right_index] is None:
            return None
        
        return self.tree[right_index]
    
    def get_parent_index(self, child_index): # O(1)
        if child_index == 0: return None
        else: return (child_index - 1) // 2

    def __str__(self): # O(1)
        return str(self.tree)
    
class Node:
    def __init__(self, course_code, value): # O(1)
        self.course_code = course_code
        self.value = value
        self.left = None
        self.right = None

def insert(data, course_code, value): # O(n) worst case
    if data is None:
        return Node(course_code, value)
        
    if course_code < data.course_code:
        data.left = insert(data.left, course_code, value)
    elif course_code > data.course_code:
        data.right = insert(data.right, course_code, value)

    return data

def search(data, course_code): # O(log n)
    if data is None:
        return None
    
    if course_code == data.course_code:
        return data
    
    if course_code < data.course_code:
        return search(data.left, course_code)
    
    return search(data.right, course_code)
    
data = None

import os
file_path = os.path.join(os.path.dirname(__file__), "cpre_subject.csv")

with open(file_path, "r") as file:
    reader = csv.reader(file, delimiter="\t")
    next(reader)

    rows = list(reader)
    rows.sort(key=lambda x: int(x[0]))

    for row in rows:
        course_code = int(row[0])
        
        value = {
            "name": row[1],
            "type": row[2],
            "credit": row[3],
            "semester": row[4],
            "lecturer": [row[5]]
        }

        data = insert(data, course_code, value)

course_code_input = int(rows[-1][0])

start = time.time()

for _ in range(1000):
    node = search(data, int(course_code_input))
    if node:
        result = node.value
        print(f"\nName: {result['name']}")
        print(f"Type: {result['type']}")
        print(f"Credits: {result['credit']}")
        print(f"Semester: {result['semester']}")
        print(f"Lecturers: {', '.join(result['lecturer'])}\n")
    else:
        print("\nCourse not found.")

end = time.time()

print(f"Tree Search Time: {end - start:.6f}")