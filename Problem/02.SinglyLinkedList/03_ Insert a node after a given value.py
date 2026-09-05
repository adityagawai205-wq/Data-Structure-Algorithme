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

    def insert_at_after(self, data, target):
        new_node = Node(data)
        current = self.head

        if self.head == None:
            return "Index out range"

        for _ in range(target):
            current = current.next

        new_node.next = current.next
        current.next = new_node
        print("done")

    def display(self):
        elements = []
        current = self.head

        while current is not None:
            elements.append(str(current.data))
            current = current.next

        return " -> ".join(elements) if elements else "None"

obj = SinglyLinkedList()

obj.insert_at_beginning(10)
obj.insert_at_beginning(20)
obj.insert_at_beginning(30)
obj.insert_at_beginning(40)
obj.insert_at_beginning(50)
obj.insert_at_beginning(60)
print("Before insert")
obj.insert_at_after(90, 3)
print("After insert")

print(obj.display())
        