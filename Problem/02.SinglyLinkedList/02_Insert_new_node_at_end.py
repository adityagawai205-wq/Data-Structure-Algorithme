class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def insert_at_end(self, data):

        new_node = Node(data)

        if self.head == None:
             self.head = new_node
             return "Insert succefully!"


        current = self.head

        while current.next != None:
            current = current.next

        current.next = new_node
        print("Insert Succefully!")

    def display(self):
            elements = []
            current = self.head
    
            while current is not None:
                elements.append(str(current.data))
                current = current.next
    
            return " -> ".join(elements) if elements else "None"


obj = SinglyLinkedList()

obj.insert_at_end(30)
obj.insert_at_end(20)
obj.insert_at_end(80)
obj.insert_at_end(60)

print(obj.display())