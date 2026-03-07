import csv

class Tree:
    def __init__(self, size):
        self.tree = [None] * size

    def set_root(self, key):
        self.tree[0] = key
    
    def set_left(self, key, parent_index):
        left_index = 2 * (parent_index + 1)
        self.tree[left_index] = key

        return left_index
    
    def right_index(self, key, parent_index):
        right_index = 2 * (parent_index + 2)
        self.tree[right_index] = key

        return right_index
    
    def get_left_index(self, parent_index):
        left_index = 2 * (parent_index + 1)
        
        if parent_index >= len(self.tree) or self.tree[left_index] is None:
            return None
        
        return self.tree[left_index]
    
    def get_right_index(self, parent_index):
        right_index = 2 * (parent_index + 2)

        if parent_index >= len(self.tree) or self.tree[right_index] is None:
            return None
        
        return self.tree[right_index]
    
    def get_parent_index(self, child_index):
        if child_index == 0: return None
        else: return (child_index - 1) // 2

    def __str__(self):
        return str(self.tree)
    
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None

def insert(root, key, value):
    if root is None:
        return Node(key, value)
        
    if key < root.key:
        root.left = insert(root.left, key, value)
    else:
        root.right = insert(root.right, key, value)

    return root

def search(root, key):
    if root is None:
        return None
    
    if key == root.key:
        return root
    
    if key < root.key:
        return search(root.left, key)
    
    return search(root.right, key)
    
def inorder(root):
    if root is None:
        return
    
    inorder(root.left)

    for d in root.value:
        print(root.key, d["name"], d["lecturer"])

    inorder(root.right)

def print_semester(root, semester):
    if root is None:
        return
    
    print_semester(root.left, semester)

    for d in root.value:
        if d["semester"] == semester:
            print(root.key, d["name"], d["lecturer"])

    print_semester(root.right, semester)
    
root = None

import os
file_path = os.path.join(os.path.dirname(__file__), "cpre_subject.csv")

with open(file_path, "r") as file:
    reader = csv.reader(file, delimiter="\t")
    next(reader)

    for row in reader:
        key = int(row[0])
        
        value = {
            "name": row[1],
            "type": row[2],
            "credit": row[3],
            "semester": row[4],
            "lecturer": row[5]
        }

        node = search(root, key)

        if node:
            node.value.append(value)
        else:
            root = insert(root, key, [value])

print("All courses")
inorder(root)

print("\nSearch course 10123301")
result = search(root, 10123301)

if result:
    for d in result.value:
        print(result.key, d["name"], d["lecturer"])
else:
    print("Not found")

print("\nSemester 2 courses")
print_semester(root, "2")