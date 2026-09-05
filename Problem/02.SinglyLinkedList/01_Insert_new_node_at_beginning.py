class Node:

    def __init__(self, data):
        self.data = data
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def insert_at_beginning(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node
        print("Value succefully insert")
 
    def display(self):
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.data))
            current = current.next

        return " -> ".join(elements) if elements else "None"

        


node1 = SinglyLinkedList()
node2 = SinglyLinkedList()

node1.insert_at_beginning(20)
node1.insert_at_beginning(50)
node1.insert_at_beginning(30)

print(node1.display())




