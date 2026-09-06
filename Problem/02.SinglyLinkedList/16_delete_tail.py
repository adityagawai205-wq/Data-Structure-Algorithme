class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def delete_tail(self):

        current = self.head

        if current is None:
            return None

        if current.next is None:
            self.head = None
            return

        while current.next.next != None:

            current = current.next

        current.next = None