class Node:

    def __init__(self, data):
        self.data = data 
        self.next = None

class SinglyLinkedList:

    def __init__(self):
        self.head = None

    def delete_head(self):
        current = self.head

        if current is None:
            return None

        self.head = self.head.next

        