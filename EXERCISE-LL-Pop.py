class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        

class LinkedList:
    def __init__(self, value):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value)
            temp = temp.next
        
    def append(self, value):
        new_node = Node(value)
        if self.length == 0:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.length += 1
        return True

    def pop(self):
        #                ✏️  WRITE YOUR CODE HERE ✏️
        # +=========================================================+
        # | Description:                                            |
        # | - Remove the last node and return it (the node, not     |
        # |   its value).                                           |
        # | - Empty list: return None.                              |
        # | - The node before it becomes the new tail, and its      |
        # |   next becomes None.                                    |
        # | - Subtract 1 from length.                               |
        # | - Last node removed: set head and tail to None.         |
        # |                                                         |
        # | Steps:                                                  |
        # | 1. Replace "pass" with your code.                       |
        # | 2. Keep your code indented under the def line.          |
        # | 3. Run the file and compare your output to              |
        # |    EXPECTED OUTPUT at the bottom of the file.           |
        # +=========================================================+
        pass

 


my_linked_list = LinkedList(1)
my_linked_list.append(2)

# (2) Items - Returns 2 Node
print(my_linked_list.pop().value)
# (1) Item -  Returns 1 Node
print(my_linked_list.pop().value)
# (0) Items - Returns None
print(my_linked_list.pop())


"""
    EXPECTED OUTPUT:
    ----------------
    2
    1
    None

"""