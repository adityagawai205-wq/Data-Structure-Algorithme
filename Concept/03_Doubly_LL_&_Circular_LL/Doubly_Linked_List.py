class Node:

    def __init__(self, data = None):
        self.prev = None
        self.data = data
        self.next = None

class DoublyLL:

    def __init__(self):
        self.head = None

    def insertAtEnd(self, data):
        newNode = Node(data)

        if(self.head == None):
            self.head = newNode
            return

        current = self.head

        while (current.next != None):
            current = current.next

        current.next = newNode
        newNode.prev = current

    def insertAtHead(self, data):
        newNode = Node(data)
        current = self.head

        if self.head is None:
            return "Empty List"

        newNode.prev = None
        self.head = newNode

    def printDLL(self):
        current = self.head
        while(current.next != None):
            print(current.data, end=" <--> ")
            current = current.next
        print(current.data)

obj = DoublyLL()

obj.insertAtEnd(10)
obj.insertAtEnd(20)
obj.insertAtEnd(30)
obj.insertAtEnd(40)
obj.insertAtEnd(50)
obj.insertAtEnd(60)
obj.insertAtHead(100)
obj.printDLL()
        