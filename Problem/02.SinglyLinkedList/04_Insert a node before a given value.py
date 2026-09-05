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

    def insert_before(self, data, target):
        new_node = Node(data)
        current = self.head

        if self.head is None:
            return "Index out Range"

        for _ in range(target - 1):

            current = current.next

        new_node.next = current.next
        current.next = new_node

    def display(self):
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.data))
            current = current.next

        return " -> ".join(elements) if elements else "None"

obj = SinglyLinkedList()


        