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
    
TTree = Tree(6)
TTree.set_root("gay")
TTree.set_left("Gaier", 0)
left = TTree.get_left_index(0)
print(left)